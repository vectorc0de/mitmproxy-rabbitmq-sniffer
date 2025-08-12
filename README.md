# MITMProxy RabbitMQ Sniffer

This project uses mitmproxy to intercept HTTP/HTTPS traffic and sends the captured text content (HTML, JSON, plain text) to a RabbitMQ queue for further processing.

## Features

- **Traffic Interception:** Uses `mitmproxy` as an addon to inspect HTTP/S flows.
- **Message Producer:** Sends captured data to a RabbitMQ queue.
- **Robust Architecture:**
  - Centralized configuration using environment variables (`.env`).
  - Singleton pattern for efficient management of the RabbitMQ connection.
  - Modular code with separation of concerns.

## Requirements

- Python 3.8+
- Docker (Recommended for running RabbitMQ)
- A browser or system configured to use the `mitmproxy` proxy.

## Installation

1.  **Clone the repository (or create the files as described):**
    ```bash
    git clone https://github.com/vectorc0de/mitmproxy-rabbitmq-sniffer
    cd mitmproxy_rabbitmq
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up the environment:**
    Create a `.env` file from the example and adjust it if necessary.
    ```bash
    cp .env.example .env
    ```

5.  **Start RabbitMQ:**
    The easiest way is by using Docker.
    ```bash
    docker run -d --hostname my-rabbit --name some-rabbit -p 5672:5672 -p 15672:15672 rabbitmq:3-management
    ```
    This will start a RabbitMQ container with its management dashboard at `http://localhost:15672`.

## Usage

1.  **Run the sniffer:**
    Make sure your virtual environment is activated.
    ```bash
    chmod +x run.sh
    ./run.sh
    ```
    This will start `mitmdump` with the addon. By default, it will run on `http://localhost:8080`.

2.  **Configure your proxy:**
    Configure your browser or operating system to use `http://localhost:8080` as an HTTP/HTTPS proxy.

3.  **Browse:**
    As you browse, any text-based traffic (HTML, JSON, etc.) will be captured and sent to the `mitm_messages` queue in RabbitMQ. You can verify this in the RabbitMQ management dashboard (user: `guest`, pass: `guest`).
