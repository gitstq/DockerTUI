"""
Main TUI application for DockerTUI.
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal, TabbedContent, TabPane
from textual.widgets import Header, Footer, Static, Label
from textual.reactive import reactive
from textual.binding import Binding
from textual.screen import Screen
from textual import log
import asyncio
from typing import Optional

from dockertui.docker_client import docker_client, ContainerInfo
from dockertui.widgets import (
    ContainerList,
    ImageList,
    VolumeList,
    NetworkList,
    LogViewer,
    InfoPanel,
    ActionBar,
    StatusBar,
)


class MainScreen(Screen):
    """Main screen for DockerTUI."""
    
    DEFAULT_CSS = """
    MainScreen {
        layout: vertical;
    }
    
    MainScreen .main-container {
        height: 1fr;
        width: 100%;
    }
    
    MainScreen .sidebar {
        width: 1fr;
        height: 100%;
    }
    
    MainScreen .content {
        width: 2fr;
        height: 100%;
    }
    
    MainScreen .log-panel {
        height: 1fr;
        width: 100%;
    }
    
    MainScreen TabbedContent {
        height: 1fr;
    }
    
    MainScreen TabPane {
        padding: 0;
    }
    """
    
    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("r", "refresh", "Refresh"),
        Binding("s", "start", "Start"),
        Binding("x", "stop", "Stop"),
        Binding("t", "restart", "Restart"),
        Binding("d", "remove", "Delete"),
        Binding("l", "logs", "Logs"),
        Binding("i", "info", "Info"),
        Binding("1", "tab_containers", "Containers"),
        Binding("2", "tab_images", "Images"),
        Binding("3", "tab_volumes", "Volumes"),
        Binding("4", "tab_networks", "Networks"),
    ]
    
    selected_container: reactive[Optional[ContainerInfo]] = reactive(None)
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Container(classes="main-container"):
            with TabbedContent(id="main-tabs", initial="containers"):
                with TabPane("🐳 Containers", id="containers"):
                    with Vertical(classes="sidebar"):
                        yield ContainerList(id="container-list")
                with TabPane("📦 Images", id="images"):
                    with Vertical(classes="sidebar"):
                        yield ImageList(id="image-list")
                with TabPane("💾 Volumes", id="volumes"):
                    with Vertical(classes="sidebar"):
                        yield VolumeList(id="volume-list")
                with TabPane("🌐 Networks", id="networks"):
                    with Vertical(classes="sidebar"):
                        yield NetworkList(id="network-list")
            yield ActionBar(id="action-bar")
        yield StatusBar(id="status-bar")
        yield Footer()
    
    def on_mount(self):
        """Initialize the app."""
        self._connect_docker()
        self._start_refresh_loop()
    
    def _connect_docker(self):
        """Connect to Docker daemon."""
        if docker_client.connect():
            self._update_status("✅ Connected to Docker")
            self._refresh_all()
        else:
            self._update_status(f"❌ Docker connection failed: {docker_client.error}")
    
    def _start_refresh_loop(self):
        """Start the auto-refresh loop."""
        self._refresh_task = asyncio.create_task(self._refresh_loop())
    
    async def _refresh_loop(self):
        """Auto-refresh loop."""
        while True:
            await asyncio.sleep(5)
            if docker_client.is_connected:
                self._refresh_containers()
    
    def _update_status(self, msg: str):
        """Update status bar."""
        status_bar = self.query_one("#status-bar", StatusBar)
        status_bar.set_message(msg)
    
    def _refresh_all(self):
        """Refresh all data."""
        self._refresh_containers()
        self._refresh_images()
        self._refresh_volumes()
        self._refresh_networks()
    
    def _refresh_containers(self):
        """Refresh container list."""
        try:
            containers = docker_client.get_containers()
            container_list = self.query_one("#container-list", ContainerList)
            container_list.update_containers(containers)
        except Exception as e:
            self._update_status(f"Error refreshing containers: {e}")
    
    def _refresh_images(self):
        """Refresh image list."""
        try:
            images = docker_client.get_images()
            image_list = self.query_one("#image-list", ImageList)
            image_list.update_images(images)
        except Exception as e:
            self._update_status(f"Error refreshing images: {e}")
    
    def _refresh_volumes(self):
        """Refresh volume list."""
        try:
            volumes = docker_client.get_volumes()
            volume_list = self.query_one("#volume-list", VolumeList)
            volume_list.update_volumes(volumes)
        except Exception as e:
            self._update_status(f"Error refreshing volumes: {e}")
    
    def _refresh_networks(self):
        """Refresh network list."""
        try:
            networks = docker_client.get_networks()
            network_list = self.query_one("#network-list", NetworkList)
            network_list.update_networks(networks)
        except Exception as e:
            self._update_status(f"Error refreshing networks: {e}")
    
    def on_container_list_container_selected(self, event: ContainerList.ContainerSelected):
        """Handle container selection."""
        self.selected_container = event.container
        self._update_status(f"Selected: {event.container.name}")
    
    def on_action_bar_action_requested(self, event: ActionBar.ActionRequested):
        """Handle action bar button press."""
        self._handle_action(event.action)
    
    def _handle_action(self, action: str):
        """Handle an action."""
        if action == "refresh":
            self._refresh_all()
            self._update_status("✅ Refreshed")
            return
        
        if not self.selected_container:
            self._update_status("⚠️ No container selected")
            return
        
        container = self.selected_container
        
        if action == "start":
            if docker_client.start_container(container.id):
                self._update_status(f"✅ Started {container.name}")
                self._refresh_containers()
            else:
                self._update_status(f"❌ Failed to start {container.name}")
        
        elif action == "stop":
            if docker_client.stop_container(container.id):
                self._update_status(f"✅ Stopped {container.name}")
                self._refresh_containers()
            else:
                self._update_status(f"❌ Failed to stop {container.name}")
        
        elif action == "restart":
            if docker_client.restart_container(container.id):
                self._update_status(f"✅ Restarted {container.name}")
                self._refresh_containers()
            else:
                self._update_status(f"❌ Failed to restart {container.name}")
        
        elif action == "remove":
            if docker_client.remove_container(container.id, force=True):
                self._update_status(f"✅ Removed {container.name}")
                self.selected_container = None
                self._refresh_containers()
            else:
                self._update_status(f"❌ Failed to remove {container.name}")
        
        elif action == "logs":
            logs = docker_client.get_container_logs(container.id)
            self.app.push_screen(LogScreen(container.name, logs))
    
    def action_refresh(self):
        """Refresh action."""
        self._refresh_all()
        self._update_status("✅ Refreshed")
    
    def action_start(self):
        """Start container action."""
        self._handle_action("start")
    
    def action_stop(self):
        """Stop container action."""
        self._handle_action("stop")
    
    def action_restart(self):
        """Restart container action."""
        self._handle_action("restart")
    
    def action_remove(self):
        """Remove container action."""
        self._handle_action("remove")
    
    def action_logs(self):
        """View logs action."""
        self._handle_action("logs")
    
    def action_info(self):
        """Show Docker info."""
        info = docker_client.get_docker_info()
        self.app.push_screen(InfoScreen(info))
    
    def action_tab_containers(self):
        """Switch to containers tab."""
        tabs = self.query_one("#main-tabs")
        tabs.active = "containers"
    
    def action_tab_images(self):
        """Switch to images tab."""
        tabs = self.query_one("#main-tabs")
        tabs.active = "images"
    
    def action_tab_volumes(self):
        """Switch to volumes tab."""
        tabs = self.query_one("#main-tabs")
        tabs.active = "volumes"
    
    def action_tab_networks(self):
        """Switch to networks tab."""
        tabs = self.query_one("#main-tabs")
        tabs.active = "networks"


class LogScreen(Screen):
    """Screen for viewing container logs."""
    
    DEFAULT_CSS = """
    LogScreen {
        layout: vertical;
    }
    
    LogScreen .log-container {
        height: 1fr;
        width: 100%;
    }
    
    LogScreen .header {
        height: auto;
        background: $primary;
        color: $text-on-primary;
        padding: 1;
    }
    """
    
    BINDINGS = [
        Binding("escape,q", "back", "Back"),
    ]
    
    def __init__(self, container_name: str, logs: str, **kwargs):
        super().__init__(**kwargs)
        self._container_name = container_name
        self._logs = logs
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Container(classes="log-container"):
            yield Label(f"📋 Logs: {self._container_name}", classes="header")
            yield LogViewer(id="log-viewer")
        yield Footer()
    
    def on_mount(self):
        """Initialize the screen."""
        log_viewer = self.query_one("#log-viewer", LogViewer)
        log_viewer.update_logs(self._logs)
    
    def action_back(self):
        """Go back to main screen."""
        self.app.pop_screen()


class InfoScreen(Screen):
    """Screen for displaying Docker info."""
    
    DEFAULT_CSS = """
    InfoScreen {
        layout: vertical;
    }
    
    InfoScreen .info-container {
        height: 1fr;
        width: 100%;
        padding: 1;
    }
    """
    
    BINDINGS = [
        Binding("escape,q", "back", "Back"),
    ]
    
    def __init__(self, info: dict, **kwargs):
        super().__init__(**kwargs)
        self._info = info
    
    def compose(self) -> ComposeResult:
        yield Header()
        with Container(classes="info-container"):
            yield InfoPanel(id="info-panel")
        yield Footer()
    
    def on_mount(self):
        """Initialize the screen."""
        info_panel = self.query_one("#info-panel", InfoPanel)
        info_panel.update_info(self._info)
    
    def action_back(self):
        """Go back to main screen."""
        self.app.pop_screen()


class DockerTUIApp(App):
    """DockerTUI Application."""
    
    CSS_PATH = None  # We use DEFAULT_CSS instead
    
    TITLE = "🐳 DockerTUI"
    SUB_TITLE = "Docker Container Manager"
    
    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("ctrl+c", "quit", "Quit"),
    ]
    
    SCREENS = {
        "main": MainScreen,
    }
    
    def on_mount(self):
        """Mount the main screen."""
        self.push_screen("main")


def main():
    """Main entry point."""
    app = DockerTUIApp()
    app.run()


if __name__ == "__main__":
    main()
