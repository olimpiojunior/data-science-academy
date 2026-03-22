# Real-Time Cryptocurrency Monitoring with Kafka, MongoDB & Streamlit

A real-time data pipeline that streams cryptocurrency market data using **Apache Kafka**, stores it in **MongoDB**, and visualizes it through **Streamlit** dashboards and **Jupyter Notebooks**.

## Architecture

```
CoinCap REST API
       │
       ▼  (Producer fetches top 10 cryptos every 15s)
┌──────────────┐
│  Kafka Topic │  dsa-p6-crypto-topic
└──────┬───────┘
       │
       ▼  (Consumer reads, filters & persists)
┌──────────────┐
│   MongoDB    │  dsa_p6_crypto_collection
└──────┬───────┘
       │
       ▼  (Queries & renders charts)
┌──────────────────────────────────┐
│  Streamlit App  /  Notebooks    │
└──────────────────────────────────┘
```

## Tech Stack

| Component       | Technology                          |
|-----------------|-------------------------------------|
| Streaming       | Apache Kafka 7.3.2 (Confluent)      |
| Coordination    | Apache Zookeeper 7.3.2              |
| Database        | MongoDB (latest)                    |
| Language        | Python 3.11                         |
| Visualization   | Streamlit, Matplotlib, Seaborn      |
| Data Processing | Pandas, NumPy                       |
| Containerization| Docker / Docker Compose             |

## Project Structure

```
├── docker-compose.yml           # Zookeeper, Kafka & MongoDB containers
├── dsa_config.conf              # Kafka, API & MongoDB settings
├── 01-DSA-Cria-Topico-Kafka.ipynb   # Step 1 – Create Kafka topic
├── 02-DSA-Kafka-Producer.ipynb      # Step 2 – Produce crypto data to Kafka
├── 03-DSA-Kafka-Consumer.ipynb      # Step 3 – Consume from Kafka & store in MongoDB
├── 04-DSA-DataViz.ipynb             # Step 4 – Exploratory visualization from MongoDB
├── dsa-projeto6-app.py             # Streamlit dashboard app
├── requirements.txt                # Pinned Python dependencies
└── requirements_compat.txt         # Unpinned dependencies (compatibility)
```

## Getting Started

### Prerequisites

- **Docker Desktop** (or Docker Engine + Compose)
- **Python 3.11**
- **Conda** (recommended) or virtualenv

### 1. Start the Infrastructure

```bash
docker-compose up -d
```

This launches three containers:

| Service    | Port  |
|------------|-------|
| Zookeeper  | 2181  |
| Kafka      | 9092  |
| MongoDB    | 27018 |

### 2. Set Up the Python Environment

```bash
conda create --name dsaprojeto6 python=3.11
conda activate dsaprojeto6
pip install -r requirements.txt
```

### 3. Run the Pipeline

Open Jupyter Notebook and execute the notebooks **in order**:

```bash
jupyter notebook
```

1. **01-DSA-Cria-Topico-Kafka.ipynb** — Creates the Kafka topic `dsa-p6-crypto-topic`.
2. **02-DSA-Kafka-Producer.ipynb** — Connects to the [CoinCap API](https://coincap.io/), fetches the top 10 cryptocurrencies, and publishes them to Kafka every 15 seconds.
3. **03-DSA-Kafka-Consumer.ipynb** — Consumes messages from Kafka and inserts the records into MongoDB.
4. **04-DSA-DataViz.ipynb** — Queries MongoDB and generates price charts per cryptocurrency.

### 4. Launch the Streamlit Dashboard

```bash
streamlit run dsa-projeto6-app.py
```

The dashboard provides:

- Real-time **price** and **price change** metrics
- Interactive **currency selector** (sidebar)
- Styled **line chart** with average price reference line
- Preview table of the latest records

## Cleanup

```bash
# Stop containers
docker-compose down

# Remove Python environment
conda deactivate
conda remove --name dsaprojeto6 --all
```
