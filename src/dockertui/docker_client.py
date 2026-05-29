"""
Docker client wrapper for DockerTUI.
Provides a clean interface for Docker operations.
"""

import docker
from docker.models.containers import Container
from docker.models.images import Image
from docker.models.volumes import Volume
from docker.models.networks import Network
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
from datetime import datetime
import humanize


@dataclass
class ContainerInfo:
    """Data class for container information."""
    id: str
    name: str
    image: str
    status: str
    state: str
    created: datetime
    ports: List[str]
    cpu_percent: float
    memory_usage: str
    memory_percent: float
    network_rx: str
    network_tx: str
    
    @property
    def short_id(self) -> str:
        return self.id[:12]
    
    @property
    def is_running(self) -> bool:
        return self.state == "running"


@dataclass
class ImageInfo:
    """Data class for image information."""
    id: str
    tags: List[str]
    size: str
    created: datetime
    
    @property
    def short_id(self) -> str:
        return self.id[:12] if self.id.startswith("sha256:") else self.id[:12]
    
    @property
    def tag_str(self) -> str:
        return ", ".join(self.tags) if self.tags else "<none>"


@dataclass
class VolumeInfo:
    """Data class for volume information."""
    name: str
    driver: str
    mountpoint: str
    created: datetime
    
    @property
    def short_name(self) -> str:
        return self.name[:20] + "..." if len(self.name) > 20 else self.name


@dataclass
class NetworkInfo:
    """Data class for network information."""
    id: str
    name: str
    driver: str
    scope: str
    subnet: str
    
    @property
    def short_id(self) -> str:
        return self.id[:12]


class DockerClient:
    """Docker client wrapper for DockerTUI."""
    
    def __init__(self):
        self._client: Optional[docker.DockerClient] = None
        self._error: Optional[str] = None
    
    def connect(self) -> bool:
        """Connect to Docker daemon."""
        try:
            self._client = docker.from_env()
            self._client.ping()
            self._error = None
            return True
        except docker.errors.DockerException as e:
            self._error = str(e)
            self._client = None
            return False
    
    def disconnect(self):
        """Disconnect from Docker daemon."""
        if self._client:
            self._client.close()
            self._client = None
    
    @property
    def is_connected(self) -> bool:
        return self._client is not None
    
    @property
    def error(self) -> Optional[str]:
        return self._error
    
    @property
    def client(self) -> Optional[docker.DockerClient]:
        return self._client
    
    def get_containers(self, all: bool = True) -> List[ContainerInfo]:
        """Get list of containers."""
        if not self._client:
            return []
        
        containers = []
        try:
            for container in self._client.containers.list(all=all):
                stats = {}
                if container.status == "running":
                    try:
                        stats = container.stats(stream=False)
                    except Exception:
                        pass
                
                # Parse ports
                ports = []
                port_bindings = container.attrs.get("NetworkSettings", {}).get("Ports", {})
                for container_port, host_ports in port_bindings.items():
                    if host_ports:
                        for hp in host_ports:
                            ports.append(f"{hp['HostIp']}:{hp['HostPort']}->{container_port}")
                    else:
                        ports.append(container_port)
                
                # Calculate resource usage
                cpu_percent = 0.0
                memory_usage = "0B"
                memory_percent = 0.0
                network_rx = "0B"
                network_tx = "0B"
                
                if stats:
                    # CPU calculation
                    cpu_stats = stats.get("cpu_stats", {})
                    precpu_stats = stats.get("precpu_stats", {})
                    cpu_delta = cpu_stats.get("cpu_usage", {}).get("total_usage", 0) - \
                               precpu_stats.get("cpu_usage", {}).get("total_usage", 0)
                    system_delta = cpu_stats.get("system_cpu_usage", 0) - \
                                  precpu_stats.get("system_cpu_usage", 0)
                    if system_delta > 0 and cpu_delta > 0:
                        cpu_percent = (cpu_delta / system_delta) * 100.0
                    
                    # Memory calculation
                    mem_stats = stats.get("memory_stats", {})
                    memory_usage = humanize.naturalsize(mem_stats.get("usage", 0))
                    if mem_stats.get("limit", 0) > 0:
                        memory_percent = (mem_stats.get("usage", 0) / mem_stats.get("limit", 0)) * 100.0
                    
                    # Network calculation
                    networks = stats.get("networks", {})
                    total_rx = sum(n.get("rx_bytes", 0) for n in networks.values())
                    total_tx = sum(n.get("tx_bytes", 0) for n in networks.values())
                    network_rx = humanize.naturalsize(total_rx)
                    network_tx = humanize.naturalsize(total_tx)
                
                containers.append(ContainerInfo(
                    id=container.id,
                    name=container.name,
                    image=container.image.tags[0] if container.image.tags else container.image.id[:12],
                    status=container.status,
                    state=container.attrs.get("State", {}).get("Status", "unknown"),
                    created=datetime.fromisoformat(container.attrs.get("Created", "").replace("Z", "+00:00")),
                    ports=ports,
                    cpu_percent=cpu_percent,
                    memory_usage=memory_usage,
                    memory_percent=memory_percent,
                    network_rx=network_rx,
                    network_tx=network_tx,
                ))
        except Exception as e:
            self._error = str(e)
        
        return containers
    
    def get_images(self) -> List[ImageInfo]:
        """Get list of images."""
        if not self._client:
            return []
        
        images = []
        try:
            for image in self._client.images.list():
                images.append(ImageInfo(
                    id=image.id,
                    tags=image.tags,
                    size=humanize.naturalsize(image.attrs.get("Size", 0)),
                    created=datetime.fromisoformat(image.attrs.get("Created", "").replace("Z", "+00:00")),
                ))
        except Exception as e:
            self._error = str(e)
        
        return images
    
    def get_volumes(self) -> List[VolumeInfo]:
        """Get list of volumes."""
        if not self._client:
            return []
        
        volumes = []
        try:
            for volume in self._client.volumes.list():
                volumes.append(VolumeInfo(
                    name=volume.name,
                    driver=volume.attrs.get("Driver", "local"),
                    mountpoint=volume.attrs.get("Mountpoint", ""),
                    created=datetime.fromisoformat(volume.attrs.get("CreatedAt", "").replace("Z", "+00:00")) if volume.attrs.get("CreatedAt") else datetime.now(),
                ))
        except Exception as e:
            self._error = str(e)
        
        return volumes
    
    def get_networks(self) -> List[NetworkInfo]:
        """Get list of networks."""
        if not self._client:
            return []
        
        networks = []
        try:
            for network in self._client.networks.list():
                subnet = ""
                ipam = network.attrs.get("IPAM", {}).get("Config", [])
                if ipam:
                    subnet = ipam[0].get("Subnet", "")
                
                networks.append(NetworkInfo(
                    id=network.id,
                    name=network.name,
                    driver=network.attrs.get("Driver", "bridge"),
                    scope=network.attrs.get("Scope", "local"),
                    subnet=subnet,
                ))
        except Exception as e:
            self._error = str(e)
        
        return networks
    
    def start_container(self, container_id: str) -> bool:
        """Start a container."""
        if not self._client:
            return False
        try:
            container = self._client.containers.get(container_id)
            container.start()
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def stop_container(self, container_id: str) -> bool:
        """Stop a container."""
        if not self._client:
            return False
        try:
            container = self._client.containers.get(container_id)
            container.stop()
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def restart_container(self, container_id: str) -> bool:
        """Restart a container."""
        if not self._client:
            return False
        try:
            container = self._client.containers.get(container_id)
            container.restart()
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def remove_container(self, container_id: str, force: bool = False) -> bool:
        """Remove a container."""
        if not self._client:
            return False
        try:
            container = self._client.containers.get(container_id)
            container.remove(force=force)
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def get_container_logs(self, container_id: str, tail: int = 100) -> str:
        """Get container logs."""
        if not self._client:
            return ""
        try:
            container = self._client.containers.get(container_id)
            logs = container.logs(tail=tail).decode("utf-8", errors="replace")
            return logs
        except Exception as e:
            self._error = str(e)
            return f"Error: {e}"
    
    def remove_image(self, image_id: str, force: bool = False) -> bool:
        """Remove an image."""
        if not self._client:
            return False
        try:
            self._client.images.remove(image_id, force=force)
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def remove_volume(self, volume_name: str, force: bool = False) -> bool:
        """Remove a volume."""
        if not self._client:
            return False
        try:
            volume = self._client.volumes.get(volume_name)
            volume.remove(force=force)
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def remove_network(self, network_id: str) -> bool:
        """Remove a network."""
        if not self._client:
            return False
        try:
            network = self._client.networks.get(network_id)
            network.remove()
            return True
        except Exception as e:
            self._error = str(e)
            return False
    
    def get_docker_info(self) -> Dict[str, Any]:
        """Get Docker system information."""
        if not self._client:
            return {}
        try:
            info = self._client.info()
            version = self._client.version()
            return {
                "version": version.get("Version", "unknown"),
                "api_version": version.get("ApiVersion", "unknown"),
                "os": info.get("OperatingSystem", "unknown"),
                "architecture": info.get("Architecture", "unknown"),
                "cpus": info.get("NCPU", 0),
                "memory": humanize.naturalsize(info.get("MemTotal", 0)),
                "containers": info.get("Containers", 0),
                "containers_running": info.get("ContainersRunning", 0),
                "containers_stopped": info.get("ContainersStopped", 0),
                "images": info.get("Images", 0),
                "docker_root": info.get("DockerRootDir", "unknown"),
            }
        except Exception as e:
            self._error = str(e)
            return {}


# Global docker client instance
docker_client = DockerClient()
