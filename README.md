# IOTNarad - Agricultural Dashboard Android App

A mobile Android application built with Flet (Python) that provides a comprehensive IoT dashboard for agricultural monitoring and management.

## Features

- **Login Page**: Secure authentication interface
- **Dashboard**: Real-time monitoring of:
  - Soil Parameters (Moisture, Temperature, pH, Conductivity)
  - Atmospheric Parameters (Air Temperature, Humidity, Wind Speed, Solar Radiation)
  - Additional Parameters (Rainfall, Leaf Wetness, CO2 Level, Irrigation Status)
  - Historical Trends Charts
- **Sensor Management**: View and monitor all connected sensors
- **Analytics**: Growth analysis, water usage, yield prediction, and optimal conditions
- **Reports**: Download daily, weekly, and monthly reports
- **Settings**: Configure alert thresholds, data collection intervals, and notifications

## Requirements

- Python 3.8 or higher
- Flet >= 0.21.0

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the App

### For Testing (Desktop/Web):

```bash
python main.py
```

### For Android Development:

1. Install Flet Android dependencies:
```bash
pip install flet
```

2. Run on Android device/emulator:
```bash
flet build apk -o app.apk
```

Or for direct deployment:
```bash
flet build apk --build-number 1 --build-name 1.0.0
```

### Building Android APK:

```bash
flet build apk
```

This will create an APK file in the current directory.

### Installing on Android Device:

1. Transfer the generated APK to your Android device
2. Enable "Install from Unknown Sources" in Android settings
3. Open the APK file and install

## Project Structure

```
app_agree/
├── main.py           # Main application code
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

## Usage

1. Launch the app
2. Login with your credentials (currently accepts any credentials for testing)
3. Navigate through different sections using the menu drawer (hamburger icon)
4. View real-time sensor data on the dashboard
5. Monitor sensors, view analytics, download reports, and configure settings

## Color Scheme

The app uses a green-themed color palette matching agricultural/IoT aesthetics:
- Primary Green: #2d8659
- Background: #f5f7fa
- Cards: #ffffff

## Notes

- The app currently uses mock data for demonstration purposes
- Sensor readings are randomly generated for testing
- Device Configuration page is excluded as per requirements
- All charts and graphs are interactive and responsive

## Future Enhancements

- Connect to real IoT backend API
- Add authentication with real user credentials
- Implement real-time data updates via WebSocket
- Add offline data caching
- Implement push notifications

