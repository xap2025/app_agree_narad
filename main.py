import flet as ft
import random
import datetime
from typing import Dict, List

# Color scheme matching the dashboard
COLORS = {
    'primary': '#2d8659',
    'secondary': '#4a9d73',
    'background': '#f5f7fa',
    'card': '#ffffff',
    'text': '#333333',
    'success': '#28a745',
    'warning': '#ffc107',
    'danger': '#dc3545',
    'info': '#17a2b8',
    'sidebar': '#1e3a2f',
    'accent': '#3d8d64'
}

class IoTDashboardApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_page = "dashboard"
        self.logged_in = False
        self.drawer = None
        self.setup_page()
        
    def setup_page(self):
        self.page.title = "IOTNarad - Agricultural Dashboard"
        self.page.bgcolor = COLORS['background']
        self.page.padding = 0
        self.page.theme_mode = ft.ThemeMode.LIGHT
        
        # Initialize with login page
        self.show_login_page()
        
    def show_login_page(self):
        self.page.clean()
        
        username_field = ft.TextField(
            label="Username",
            prefix_icon=ft.Icons.PERSON,
            border_radius=10,
            width=300,
        )
        
        password_field = ft.TextField(
            label="Password",
            prefix_icon=ft.Icons.LOCK,
            password=True,
            can_reveal_password=True,
            border_radius=10,
            width=300,
        )
        
        error_message = ft.Text("", color=COLORS['danger'], size=12)
        
        def login_handler(e):
            if username_field.value and password_field.value:
                error_message.value = ""
                error_message.visible = False
                self.handle_login(e)
            else:
                error_message.value = "Please enter both username and password"
                error_message.visible = True
            self.page.update()
        
        self.page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(ft.Icons.PARK, size=60, color=COLORS['primary']),
                                    ft.Text("IOTNarad", size=32, weight=ft.FontWeight.BOLD, color=COLORS['primary']),
                                    ft.Text("Agricultural Dashboard", size=16, color=COLORS['text']),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=10,
                            ),
                            alignment=ft.alignment.center,
                            padding=20,
                        ),
                        username_field,
                        password_field,
                        error_message,
                        ft.ElevatedButton(
                            "Login",
                            icon=ft.Icons.INPUT,
                            on_click=login_handler,
                            bgcolor=COLORS['primary'],
                            color="white",
                            width=300,
                            height=50,
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=20,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                width=self.page.width,
                height=self.page.height,
                alignment=ft.alignment.center,
                expand=True,
                bgcolor=COLORS['background'],
            )
        )
        
    def handle_login(self, e):
        self.logged_in = True
        self.show_main_app()
        
    def show_main_app(self):
        self.page.clean()
        
        # Create drawer for mobile navigation
        self.create_drawer()
        
        # Main content
        main_content = self.create_main_content()
        
        # Layout - use responsive design
        self.page.add(
            ft.Row(
                [
                    main_content,
                ],
                expand=True,
                spacing=0,
            )
        )
        
        # Set drawer
        self.page.drawer = self.drawer
        
        # Set initial page
        self.show_page("dashboard")
        
    def create_drawer(self):
        nav_items = [
            ("dashboard", ft.Icons.DASHBOARD, "Dashboard"),
            ("sensors", ft.Icons.MEMORY, "Sensors"),
            ("analytics", ft.Icons.SHOW_CHART, "Analytics"),
            ("reports", ft.Icons.DESCRIPTION, "Reports"),
            ("settings", ft.Icons.SETTINGS, "Settings"),
        ]
        
        nav_tiles = []
        for page_id, icon, label in nav_items:
            nav_tile = ft.ListTile(
                leading=ft.Icon(icon, color=COLORS['primary']),
                title=ft.Text(label),
                on_click=lambda e, p=page_id: self.navigate_page(p),
            )
            nav_tiles.append(nav_tile)
        
        logout_tile = ft.ListTile(
            leading=ft.Icon(ft.Icons.EXIT_TO_APP, color=COLORS['danger']),
            title=ft.Text("Logout"),
            on_click=self.handle_logout,
        )
        
        self.drawer = ft.NavigationDrawer(
            bgcolor=COLORS['sidebar'],
            selected_index=0,
            on_change=self.handle_drawer_change,
            controls=[
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.PARK, size=30, color="white"),
                                    ft.Text("IOTNarad", size=20, weight=ft.FontWeight.BOLD, color="white"),
                                ],
                                spacing=10,
                            ),
                        ],
                        spacing=0,
                    ),
                    padding=20,
                ),
                ft.Divider(color="white", height=1),
                *nav_tiles,
                ft.Divider(color="white", height=1),
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.PERSON, color="white"),
                            ft.Text("Admin", color="white", size=14),
                        ],
                        spacing=10,
                    ),
                    padding=15,
                ),
                logout_tile,
            ],
        )
        
    def handle_drawer_change(self, e):
        page_map = {
            0: "dashboard",
            1: "sensors",
            2: "analytics",
            3: "reports",
            4: "settings",
        }
        page_id = page_map.get(e.control.selected_index, "dashboard")
        self.navigate_page(page_id)
        
    def navigate_page(self, page_id: str):
        self.drawer.selected_index = {
            "dashboard": 0,
            "sensors": 1,
            "analytics": 2,
            "reports": 3,
            "settings": 4,
        }.get(page_id, 0)
        self.show_page(page_id)
        self.drawer.open = False
        self.page.update()
        
    def create_main_content(self):
        # Create title and timestamp text widgets that we can update
        self.header_title = ft.Text("Dashboard Overview", size=18, weight=ft.FontWeight.BOLD)
        self.header_timestamp = ft.Text(f"Last updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", size=10, color=COLORS['text'])
        
        self.header = ft.Container(
            content=ft.Column(
                [
                    # Top row: Title and timestamp
                    ft.Row(
                        [
                            self.header_title,
                            ft.Container(expand=True),  # Spacer
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            self.header_timestamp,
                            ft.Container(expand=True),  # Spacer
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    # Bottom row: Menu, Notifications, and Field dropdown
                    ft.Row(
                        [
                            ft.IconButton(
                                icon=ft.Icons.MENU,
                                on_click=lambda _: self.toggle_drawer(),
                                tooltip="Menu",
                                icon_size=24,
                            ),
                            ft.IconButton(
                                icon=ft.Icons.NOTIFICATIONS,
                                tooltip="Notifications",
                                icon_size=24,
                            ),
                            ft.Dropdown(
                                options=[
                                    ft.dropdown.Option("Field 1 - North Farm"),
                                    ft.dropdown.Option("Field 2 - South Farm"),
                                    ft.dropdown.Option("Field 3 - East Farm"),
                                ],
                                value="Field 1 - North Farm",
                                expand=True,
                                text_size=12,
                            ),
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.START,
                    ),
                ],
                spacing=8,
            ),
            padding=ft.padding.only(left=12, right=12, top=40, bottom=12),
            bgcolor=COLORS['card'],
        )
        
        self.content_area = ft.Container(
            content=ft.Column([], scroll=ft.ScrollMode.AUTO),
            padding=ft.padding.all(10),
            expand=True,
            bgcolor=COLORS['background'],
        )
        
        return ft.Container(
            content=ft.Column(
                [
                    self.header,
                    self.content_area,
                ],
                spacing=0,
                expand=True,
            ),
            expand=True,
            bgcolor=COLORS['background'],
        )
        
    def toggle_drawer(self):
        if self.drawer:
            self.drawer.open = not self.drawer.open
            self.page.update()
            
    def show_page(self, page_id: str):
        self.current_page = page_id
        
        # Update header title
        page_titles = {
            "dashboard": "Dashboard Overview",
            "sensors": "Sensor Management",
            "analytics": "Analytics & Insights",
            "reports": "Reports",
            "settings": "Settings",
        }
        self.header_title.value = page_titles.get(page_id, "Dashboard")
        self.header_timestamp.value = f"Last updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        self.page.update()
        
        # Show appropriate page content
        if page_id == "dashboard":
            self.content_area.content = self.create_dashboard_page()
        elif page_id == "sensors":
            self.content_area.content = self.create_sensors_page()
        elif page_id == "analytics":
            self.content_area.content = self.create_analytics_page()
        elif page_id == "reports":
            self.content_area.content = self.create_reports_page()
        elif page_id == "settings":
            self.content_area.content = self.create_settings_page()
            
        self.content_area.update()
        
    def create_dashboard_page(self):
        return ft.Column(
            [
                # Status Overview
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            content=self.create_status_card("System Status", "All sensors operational", ft.Icons.CHECK_CIRCLE, COLORS['success']),
                            padding=ft.padding.all(12),
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            border=ft.border.all(2, COLORS['success']),
                            col={"sm": 12, "md": 4},
                        ),
                        ft.Container(
                            content=self.create_status_card("Alerts", "2 warnings active", ft.Icons.WARNING, COLORS['warning']),
                            padding=ft.padding.all(12),
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            border=ft.border.all(2, COLORS['warning']),
                            col={"sm": 12, "md": 4},
                        ),
                        ft.Container(
                            content=self.create_status_card("Active Sensors", "12/12 connected", ft.Icons.INFO_OUTLINE, COLORS['info']),
                            padding=ft.padding.all(12),
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            border=ft.border.all(2, COLORS['info']),
                            col={"sm": 12, "md": 4},
                        ),
                    ],
                    spacing=10,
                ),
                
                # Soil Parameters
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [ft.Icon(ft.Icons.PARK, color=COLORS['primary'], size=20), ft.Text("Soil Parameters", size=18, weight=ft.FontWeight.BOLD)],
                                spacing=8,
                            ),
                            ft.ResponsiveRow(
                                [
                                    self.create_metric_card("Soil Moisture", f"{random.randint(40, 60)}%", "%", "Normal"),
                                    self.create_metric_card("Soil Temperature", f"{random.randint(20, 30)}°C", "°C", "Normal"),
                                    self.create_metric_card("Soil pH", f"{random.uniform(6.5, 7.5):.1f}", "pH", "High"),
                                    self.create_metric_card("Soil Conductivity", f"{random.uniform(1.0, 2.0):.2f}", "mS/cm", "Normal"),
                                ],
                            ),
                        ],
                        spacing=15,
                    ),
                    padding=ft.padding.all(10),
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    margin=ft.margin.only(bottom=15),
                ),
                
                # Atmospheric Parameters
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [ft.Icon(ft.Icons.CLOUD, color=COLORS['primary'], size=20), ft.Text("Atmospheric Parameters", size=18, weight=ft.FontWeight.BOLD)],
                                spacing=8,
                            ),
                            ft.ResponsiveRow(
                                [
                                    self.create_metric_card("Air Temperature", f"{random.randint(25, 35)}°C", "°C", "Normal"),
                                    self.create_metric_card("Air Humidity", f"{random.randint(50, 70)}%", "%", "Normal"),
                                    self.create_metric_card("Wind Speed", f"{random.randint(5, 15)}", "km/h", "Normal"),
                                    self.create_metric_card("Solar Radiation", f"{random.randint(500, 800)}", "W/m²", "Good"),
                                ],
                            ),
                        ],
                        spacing=15,
                    ),
                    padding=ft.padding.all(10),
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    margin=ft.margin.only(bottom=15),
                ),
                
                # Additional Parameters
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [ft.Icon(ft.Icons.SHOW_CHART, color=COLORS['primary'], size=20), ft.Text("Additional Parameters", size=18, weight=ft.FontWeight.BOLD)],
                                spacing=8,
                            ),
                            ft.ResponsiveRow(
                                [
                                    self.create_metric_card("Rainfall", f"{random.randint(0, 10)}", "mm", "Normal"),
                                    self.create_metric_card("Leaf Wetness", f"{random.randint(20, 40)}%", "%", "Normal"),
                                    self.create_metric_card("CO2 Level", f"{random.randint(350, 450)}", "ppm", "Normal"),
                                    self.create_metric_card("Irrigation Status", f"{random.randint(10, 20)}", "L/min", "Active"),
                                ],
                            ),
                        ],
                        spacing=10,
                    ),
                    padding=ft.padding.all(10),
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    margin=ft.margin.only(bottom=15),
                ),
                
                # Historical Trends
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [ft.Icon(ft.Icons.TRENDING_UP, color=COLORS['primary'], size=20), ft.Text("Historical Trends", size=18, weight=ft.FontWeight.BOLD)],
                                spacing=8,
                            ),
                            ft.ResponsiveRow(
                                [
                                    ft.Container(
                                        content=self.create_chart_card("Soil Moisture Trend (24h)", self.generate_chart_data()),
                                        col={"sm": 12, "md": 6},
                                    ),
                                    ft.Container(
                                        content=self.create_chart_card("Temperature Comparison", self.generate_chart_data()),
                                        col={"sm": 12, "md": 6},
                                    ),
                                ],
                                spacing=10,
                            ),
                        ],
                        spacing=10,
                    ),
                    padding=ft.padding.all(10),
                    bgcolor=COLORS['card'],
                    border_radius=10,
                ),
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        )
        
    def create_status_card(self, title: str, description: str, icon, color: str):
        return ft.Row(
            [
                ft.Icon(icon, size=30, color=color),
                ft.Column(
                    [
                        ft.Text(title, size=14, weight=ft.FontWeight.BOLD),
                        ft.Text(description, size=11),
                    ],
                    spacing=3,
                    expand=True,
                ),
            ],
            spacing=10,
            expand=True,
        )
        
    def create_metric_card(self, title: str, value: str, unit: str, status: str):
        status_colors = {
            "Normal": COLORS['success'],
            "High": COLORS['warning'],
            "Good": COLORS['info'],
            "Active": COLORS['success'],
        }
        
        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(title, size=14, weight=ft.FontWeight.BOLD),
                            ft.Icon(ft.Icons.MONITOR, color=COLORS['primary'], size=20),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Text(value, size=32, weight=ft.FontWeight.BOLD, color=COLORS['primary']),
                    ft.Row(
                        [
                            ft.Text(unit, size=12),
                            ft.Container(
                                content=ft.Row(
                                    [
                                        ft.Icon(ft.Icons.CIRCLE, size=8, color=status_colors.get(status, COLORS['success'])),
                                        ft.Text(status, size=12),
                                    ],
                                    spacing=5,
                                ),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                ],
                spacing=10,
            ),
            padding=20,
            bgcolor=COLORS['card'],
            border_radius=10,
            col={"sm": 12, "md": 6, "lg": 3},
        )
        
    def generate_chart_data(self):
        return [random.randint(30, 80) for _ in range(24)]
        
    def create_chart_card(self, title: str, data: List[int]):
        chart = ft.LineChart(
            data_series=[
                ft.LineChartData(
                    data_points=[ft.LineChartDataPoint(i, val) for i, val in enumerate(data)],
                    stroke_width=2,
                    color=COLORS['primary'],
                ),
            ],
            border=ft.border.all(1, ft.Colors.GREY_400),
            left_axis=ft.ChartAxis(labels_size=40),
            bottom_axis=ft.ChartAxis(labels_size=40),
            tooltip_bgcolor=ft.Colors.with_opacity(0.8, ft.Colors.BLUE_GREY),
            min_y=0,
            max_y=100,
            expand=True,
        )
        
        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(title, size=16, weight=ft.FontWeight.BOLD),
                    ft.Container(
                        content=chart,
                        height=200,
                        expand=True,
                    ),
                ],
                spacing=10,
            ),
            padding=20,
            bgcolor=COLORS['card'],
            border_radius=10,
            expand=True,
        )
        
    def create_sensors_page(self):
        sensors = [
            ("Soil Moisture Sensor #1", "Zone A1", "85%", "2 min ago", True),
            ("Temperature Sensor #1", "Zone A1", "92%", "2 min ago", True),
            ("pH Sensor #1", "Zone A2", "78%", "3 min ago", True),
            ("Weather Station #1", "Zone B1", "45%", "15 min ago", False),
        ]
        
        sensor_cards = []
        for name, location, battery, last_reading, online in sensors:
            sensor_cards.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.MEMORY, size=30, color=COLORS['primary']),
                                    ft.Container(
                                        content=ft.Icon(
                                            ft.Icons.CIRCLE,
                                            size=12,
                                            color=COLORS['success'] if online else COLORS['danger'],
                                        ),
                                        border_radius=6,
                                        bgcolor=COLORS['success'] if online else COLORS['danger'],
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            ft.Text(name, size=18, weight=ft.FontWeight.BOLD),
                            ft.Text(f"Location: {location}", size=14),
                            ft.Text(f"Battery: {battery}", size=14),
                            ft.Text(f"Last Reading: {last_reading}", size=14),
                        ],
                        spacing=10,
                    ),
                    padding=20,
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    col={"sm": 12, "md": 6, "lg": 3},
                )
            )
            
        return ft.Column(
            [
                ft.Container(
                    content=ft.Text("Sensor Management", size=24, weight=ft.FontWeight.BOLD),
                    margin=ft.margin.only(bottom=20),
                ),
                ft.ResponsiveRow(sensor_cards, spacing=15),
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        )
        
    def create_analytics_page(self):
        return ft.Column(
            [
                ft.Container(
                    content=ft.Text("Analytics & Insights", size=24, weight=ft.FontWeight.BOLD),
                    margin=ft.margin.only(bottom=20),
                ),
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text("Growth Analysis", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Container(
                                        content=ft.LineChart(
                                            data_series=[
                                                ft.LineChartData(
                                                    data_points=[ft.LineChartDataPoint(i, random.randint(50, 100)) for i in range(12)],
                                                    stroke_width=3,
                                                    color=COLORS['primary'],
                                                ),
                                            ],
                                            border=ft.border.all(1, ft.Colors.GREY_400),
                                            left_axis=ft.ChartAxis(labels_size=40),
                                            bottom_axis=ft.ChartAxis(labels_size=40),
                                            expand=True,
                                        ),
                                        height=250,
                                        expand=True,
                                    ),
                                ],
                                spacing=10,
                            ),
                            padding=20,
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            col={"sm": 12, "md": 6},
                        ),
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text("Water Usage", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Container(
                                        content=ft.BarChart(
                                            bar_groups=[
                                                ft.BarChartGroup(
                                                    x=0,
                                                    bar_rods=[
                                                        ft.BarChartRod(from_y=0, to_y=random.randint(50, 100), color=COLORS['info']),
                                                    ],
                                                ),
                                                ft.BarChartGroup(
                                                    x=1,
                                                    bar_rods=[
                                                        ft.BarChartRod(from_y=0, to_y=random.randint(50, 100), color=COLORS['info']),
                                                    ],
                                                ),
                                                ft.BarChartGroup(
                                                    x=2,
                                                    bar_rods=[
                                                        ft.BarChartRod(from_y=0, to_y=random.randint(50, 100), color=COLORS['info']),
                                                    ],
                                                ),
                                                ft.BarChartGroup(
                                                    x=3,
                                                    bar_rods=[
                                                        ft.BarChartRod(from_y=0, to_y=random.randint(50, 100), color=COLORS['info']),
                                                    ],
                                                ),
                                            ],
                                            border=ft.border.all(1, ft.Colors.GREY_400),
                                            left_axis=ft.ChartAxis(labels_size=40),
                                            bottom_axis=ft.ChartAxis(labels_size=40),
                                            tooltip_bgcolor=ft.Colors.with_opacity(0.8, ft.Colors.BLUE_GREY),
                                            expand=True,
                                        ),
                                        height=250,
                                        expand=True,
                                    ),
                                ],
                                spacing=10,
                            ),
                            padding=20,
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            col={"sm": 12, "md": 6},
                        ),
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text("Yield Prediction", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Container(
                                        content=ft.Column(
                                            [
                                                ft.Text("8.5", size=48, weight=ft.FontWeight.BOLD, color=COLORS['primary']),
                                                ft.Text("tons/hectare", size=16),
                                                ft.Text("Expected yield based on current conditions", size=12, color=COLORS['text']),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=10,
                                        ),
                                        alignment=ft.alignment.center,
                                        expand=True,
                                    ),
                                ],
                                spacing=10,
                            ),
                            padding=20,
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            col={"sm": 12, "md": 6},
                        ),
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text("Optimal Conditions", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text("Irrigation: Optimal", expand=True),
                                                    ft.Icon(ft.Icons.CHECK_CIRCLE, color=COLORS['success']),
                                                ],
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text("Nutrients: Needs adjustment", expand=True),
                                                    ft.Icon(ft.Icons.WARNING, color=COLORS['warning']),
                                                ],
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text("Temperature: Optimal", expand=True),
                                                    ft.Icon(ft.Icons.CHECK_CIRCLE, color=COLORS['success']),
                                                ],
                                            ),
                                        ],
                                        spacing=15,
                                    ),
                                ],
                                spacing=15,
                            ),
                            padding=20,
                            bgcolor=COLORS['card'],
                            border_radius=10,
                            col={"sm": 12, "md": 6},
                        ),
                    ],
                    spacing=15,
                ),
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        )
        
    def create_reports_page(self):
        reports = [
            ("Daily Report - Today", "Complete sensor data and analysis", "PDF"),
            ("Weekly Report", "Weekly summary and trends", "Excel"),
            ("Monthly Report", "Monthly analysis and recommendations", "PDF"),
        ]
        
        report_cards = []
        for title, description, file_type in reports:
            icon = ft.Icons.PICTURE_AS_PDF if file_type == "PDF" else ft.Icons.TABLE_CHART
            report_cards.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Icon(icon, size=50, color=COLORS['primary']),
                            ft.Text(title, size=18, weight=ft.FontWeight.BOLD),
                            ft.Text(description, size=14, color=COLORS['text']),
                            ft.ElevatedButton(
                                f"Download {file_type}",
                                icon=ft.Icons.DOWNLOAD,
                                on_click=lambda e, t=title: self.download_report(t),
                                bgcolor=COLORS['primary'],
                                color="white",
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=15,
                    ),
                    padding=30,
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    col={"sm": 12, "md": 4},
                    alignment=ft.alignment.center,
                )
            )
            
        return ft.Column(
            [
                ft.Container(
                    content=ft.Text("Reports", size=24, weight=ft.FontWeight.BOLD),
                    margin=ft.margin.only(bottom=20),
                ),
                ft.ResponsiveRow(report_cards, spacing=15),
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        )
        
    def create_settings_page(self):
        return ft.Column(
            [
                ft.Container(
                    content=ft.Text("Settings", size=24, weight=ft.FontWeight.BOLD),
                    margin=ft.margin.only(bottom=20),
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Alert Thresholds", size=18, weight=ft.FontWeight.BOLD),
                            ft.TextField(label="Soil Moisture Min (%)", value="30", width=300),
                            ft.TextField(label="Soil Moisture Max (%)", value="80", width=300),
                            ft.TextField(label="Temperature Alert (°C)", value="35", width=300),
                        ],
                        spacing=15,
                    ),
                    padding=20,
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    margin=ft.margin.only(bottom=20),
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Data Collection", size=18, weight=ft.FontWeight.BOLD),
                            ft.TextField(label="Update Interval (seconds)", value="60", width=300),
                            ft.TextField(label="Data Retention (days)", value="365", width=300),
                        ],
                        spacing=15,
                    ),
                    padding=20,
                    bgcolor=COLORS['card'],
                    border_radius=10,
                    margin=ft.margin.only(bottom=20),
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Notifications", size=18, weight=ft.FontWeight.BOLD),
                            ft.Checkbox(label="Email alerts", value=True),
                            ft.Checkbox(label="SMS alerts", value=True),
                        ],
                        spacing=15,
                    ),
                    padding=20,
                    bgcolor=COLORS['card'],
                    border_radius=10,
                ),
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        )
        
    def download_report(self, title: str):
        # Placeholder for download functionality
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(f"Downloading {title}..."),
            bgcolor=COLORS['primary'],
        )
        self.page.snack_bar.open = True
        self.page.update()
        
    def handle_logout(self, e):
        self.logged_in = False
        self.show_login_page()


def main(page: ft.Page):
    app = IoTDashboardApp(page)
    

if __name__ == "__main__":
    ft.app(target=main)

