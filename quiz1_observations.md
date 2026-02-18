# Quiz 1: UAVCAN Intrusion Dataset Analysis

**NAME:** NAMATOVU CHRISTINE  
**REG NO:** 2023BCS004

## Dataset Information

- **Dataset Name**: UAVCAN Intrusion Dataset (DroneCAN)
- **Source**: IEEE DataPort
- **File Analyzed**: type7_label.bin
- **Purpose**: This dataset contains CAN bus communication logs from Unmanned Aerial Vehicle (UAV) systems running the UAVCAN/DroneCAN protocol. It is designed for intrusion detection research and includes labeled normal and attack traffic to help develop and test security mechanisms for drone communication systems.
- **What it does**: The dataset captures real-time communication between UAV components (flight controllers, sensors, actuators) over the CAN bus network. Each message contains timing information, identifiers, and data payloads that represent commands, telemetry, and status updates. The labeled attack traffic helps researchers identify malicious patterns and develop intrusion detection systems for autonomous vehicles.



## Methodology

### Data Collection and Preparation
I selected the UAVCAN Intrusion Dataset from IEEE DataPort. The dataset consists of 10 binary files (type1_label.bin through type10_label.bin), and I chose type7_label.bin for this analysis because it represents a moderate-sized file with a good balance of normal and attack traffic, making it suitable for comprehensive statistical analysis and pattern identification.

### Data Parsing
I developed a Python script using pandas and regular expressions to parse the .bin file. Each line in the file follows the format:
```
Label (Timestamp) Interface CAN_ID [DLC] Data
```

The parser extracts six fields from each message:
- **Label**: Classification as Normal or Attack traffic
- **Timestamp**: Time in seconds when the message was captured
- **Interface**: CAN bus interface (can0)
- **CAN_ID**: Unique identifier for the message type
- **DLC**: Data Length Code (number of data bytes)
- **Data**: Hexadecimal payload data

### Statistical Analysis
I computed summary statistics across multiple dimensions:
1. **Label distribution**: Counted Normal vs Attack messages to understand the security landscape
2. **CAN ID frequency**: Identified the most active communication channels
3. **DLC distribution**: Analyzed message payload sizes
4. **Temporal patterns**: Calculated message rates and time gaps between messages
5. **Data diversity**: Examined unique data patterns to understand payload variability

### Visualization
I created a 4-panel visualization using matplotlib to present:
- Bar charts for categorical distributions (Labels, DLC)
- Horizontal bar chart for CAN ID rankings
- Time series plot for message frequency patterns

To help me identify both security-related patterns (attack traffic) and technical characteristics (communication protocols) of the UAV system.



## 5 Key Observations from Summary Statistics and Visualization

### Observation 1: Significant Attack Traffic Presence
The dataset contains 60.45% normal traffic (141,550 messages) and 39.55% attack traffic (92,612 messages). This substantial proportion of attack traffic (nearly 40%) indicates that the dataset captures a significant security incident or testing scenario. This distribution is valuable for training intrusion detection systems as it provides a balanced representation of both normal and malicious behavior.

### Observation 2: Extreme CAN ID Concentration
CAN ID 05040601 dominates the communication with 213,325 messages (91.10% of all traffic). This extreme concentration suggests this identifier represents a critical communication channel, likely a high-frequency telemetry or control message in the UAV system. The remaining 13 CAN IDs account for less than 9% of traffic, indicating a highly centralized communication architecture.

### Observation 3: Bimodal Data Length Distribution
The DLC distribution shows two dominant values: DLC 7 (45.55%) and DLC 8 (51.48%), together accounting for 97% of all messages. This bimodal pattern suggests the UAVCAN protocol primarily uses 7-byte and 8-byte payloads for communication. The near-equal split indicates two distinct message types or protocols operating simultaneously in the system.

### Observation 4: High-Frequency Real-Time Communication
The system maintains an average message rate of 975.51 messages per second with very consistent timing (average gap of 1.025ms, ranging from 0.043ms to 7.312ms). This high-frequency, low-latency communication pattern is characteristic of real-time control systems where UAVs require continuous sensor feedback and command updates for stable flight operations.

### Observation 5: High Data Pattern Diversity Indicates Dynamic Payloads
Despite the repetitive nature of CAN communication, there are 137,316 unique data patterns across 234,162 messages. Even the most common pattern appears only 735 times (0.31%). This extreme diversity suggests that the data payloads contain continuously changing sensor readings, timestamps, or state information rather than static command codes, which is typical for telemetry-heavy UAV systems.



## Visualization

![UAVCAN Dataset Analysis](uavcan_analysis.png)

The visualization includes four subplots:
1. **Label Distribution**: Bar chart showing Normal vs Attack message counts
2. **Top CAN IDs**: Horizontal bar chart of the 10 most frequent CAN identifiers
3. **Message Frequency Over Time**: Line plot showing temporal patterns in message arrival
4. **DLC Distribution**: Bar chart showing the distribution of data length codes

