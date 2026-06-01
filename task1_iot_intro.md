# Task 1 — Introduction to IoT & Device Communication
**Decodelabs IoT Internship**

---

## 1. What is IoT?

The **Internet of Things (IoT)** refers to a network of physical devices — sensors, actuators, appliances, vehicles — that are embedded with software, processors, and connectivity hardware, enabling them to collect and exchange data over the internet without requiring human-to-human interaction.

> Simply put: real-world objects that can *sense*, *communicate*, and *act* automatically.

---

## 2. IoT Architecture — 3 Layers

### Layer 1 — Perception Layer (Devices & Sensors)
This is the physical layer. It includes all hardware that interacts with the real world:
- **Sensors**: collect data (temperature, humidity, motion, light, pressure)
- **Actuators**: perform actions (turn on a fan, open a valve, trigger an alarm)
- **Microcontrollers**: Arduino, ESP32, Raspberry Pi

### Layer 2 — Network Layer (Communication)
This layer handles the transmission of data from devices to the cloud or a gateway:

| Protocol   | Use Case                        | Range       |
|------------|---------------------------------|-------------|
| Wi-Fi      | Home/office IoT devices         | ~50m        |
| Bluetooth  | Wearables, short-range devices  | ~10m        |
| MQTT       | Lightweight IoT messaging       | Internet    |
| Zigbee     | Smart home sensors              | ~100m       |
| LoRaWAN    | Agriculture, smart cities       | ~15km       |
| HTTP/REST  | Cloud API communication         | Internet    |

### Layer 3 — Application Layer (Cloud & Software)
This is where data is stored, processed, and visualized:
- **Cloud platforms**: AWS IoT, Google Cloud IoT, Azure IoT Hub
- **Dashboards**: Grafana, Node-RED, custom web dashboards
- **Actions**: automated alerts, reports, AI predictions

---

## 3. Data Flow in an IoT System

```
[Sensor] → [Microcontroller] → [Gateway/Wi-Fi] → [Cloud/Server] → [Dashboard/App]
    ↑                                                                      ↓
 Reads data                                                        Triggers action
```

**Step-by-step example — Smart Temperature System:**

1. A **DHT22 sensor** reads the room temperature every 2 seconds
2. An **ESP32 microcontroller** receives the value
3. Data is sent via **MQTT protocol** over Wi-Fi to a broker
4. A **cloud server** receives and stores the reading in a database
5. A **web dashboard** displays the value in real time
6. If temperature > 35°C → cloud sends command → **fan turns ON automatically**

---

## 4. Real-World IoT Use Cases

| Domain              | Use Case                                      |
|---------------------|-----------------------------------------------|
| 🏠 Smart Home       | Automated lighting, smart thermostats, locks  |
| 🏥 Healthcare       | Patient monitoring, wearable health trackers  |
| 🌾 Agriculture      | Soil moisture sensors, automated irrigation   |
| 🏭 Industry (IIoT)  | Machine monitoring, predictive maintenance    |
| 🚗 Transportation   | Fleet tracking, autonomous vehicles           |
| 🌆 Smart Cities     | Traffic management, waste monitoring          |
| 🔒 Security         | Motion detection, surveillance systems        |

---

## 5. Key Communication Protocols

### MQTT (Message Queuing Telemetry Transport)
- Lightweight publish/subscribe protocol
- Ideal for low-bandwidth, high-latency networks
- Used by: smart sensors, industrial IoT

### HTTP/REST
- Standard web protocol
- Used for cloud APIs and dashboards
- Heavier than MQTT but universally supported

### WebSocket
- Enables real-time bidirectional communication
- Used in live dashboards and monitoring systems

---

## 6. Summary

| Concept          | Description                                      |
|------------------|--------------------------------------------------|
| IoT              | Network of connected physical devices            |
| Sensor           | Collects real-world data                         |
| Actuator         | Executes a physical action                       |
| Gateway          | Bridges devices to the internet                  |
| Cloud            | Stores, processes, and analyzes data             |
| MQTT             | Lightweight IoT communication protocol           |
| Dashboard        | Visualizes IoT data in real time                 |

---

*Decodelabs IoT Internship — Task 1: Introduction to IoT & Device Communication*