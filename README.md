# Smart Garage Gate System (ESP32 + MicroPython)

A simulated smart parking/garage controller built on an ESP32 using MicroPython in Wokwi. It tracks vehicle entry and exit events up to a capacity of 15 cars and updates status indicator LEDs in real time.

**Live Simulation:** [Open in Wokwi]([https://wokwi.com](https://wokwi.com/projects/472995737004548097))

## How It Works
- **Entry Button (GPIO 12):** Increments the car counter (up to 15) and blinks the Yellow LED (GPIO 2).
- **Exit Button (GPIO 14):** Decrements the car counter (down to 0) and blinks the Blue LED (GPIO 4).
- **Capacity Status:**
  - `0–14 cars`: Green LED (GPIO 18) is **ON**, Red LED (GPIO 19) is **OFF**.
  - `15 cars (Full)`: Green LED (GPIO 18) turns **OFF**, Red LED (GPIO 19) turns **ON**.

## Pinout & Components

  | Component | ESP32 Pin | Notes |
  | :--- | :--- | :--- |
  | Entry Pushbutton | GPIO 12 | Internal `PULL_DOWN` enabled |
  | Exit Pushbutton | GPIO 14 | Internal `PULL_DOWN` enabled |
  | Green LED (Available) | GPIO 18 | 1kΩ current-limiting resistor |
  | Red LED (Full) | GPIO 19 | 1kΩ current-limiting resistor |
  | Yellow LED (Entry Blink) | GPIO 2 | 1kΩ current-limiting resistor |
  | Blue LED (Exit Blink) | GPIO 4 | 1kΩ current-limiting resistor |

## Documentation
- [System Block Diagram (IPO)](./docs/)
- [Garage Capacity Truth Table](./docs/)

