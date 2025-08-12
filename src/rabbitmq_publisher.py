import pika
from pika.exceptions import AMQPConnectionError
import logging
from src import config

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class RabbitMQPublisher:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(RabbitMQPublisher, cls).__new__(cls)
            cls._instance._connection = None
            cls._instance._channel = None
            cls._instance._connect()
        return cls._instance

    def _connect(self):
        try:
            logging.info(f"Connecting to RabbitMQ at {config.RABBITMQ_HOST}:{config.RABBITMQ_PORT}")
            params = pika.ConnectionParameters(host=config.RABBITMQ_HOST, port=config.RABBITMQ_PORT)
            self._connection = pika.BlockingConnection(params)
            self._channel = self._connection.channel()
            self._channel.queue_declare(queue=config.RABBITMQ_QUEUE, durable=True)
            logging.info(f"Connection with RabbitMQ established. Queue '{config.RABBITMQ_QUEUE}' is ready.")
        except AMQPConnectionError as e:
            logging.error(f"Could not connect to RabbitMQ: {e}")
            self._connection = None
            self._channel = None

    def publish(self, message: str):
        """Publishes a message to the configured queue."""
        if not self._channel or self._channel.is_closed:
            logging.warning("RabbitMQ channel is not available. Attempting to reconnect...")
            self._connect()
        
        if not self._channel:
            logging.error("Cannot publish message, no connection to RabbitMQ.")
            return

        try:
            self._channel.basic_publish(
                exchange='',
                routing_key=config.RABBITMQ_QUEUE,
                body=message.encode('utf-8'),
                properties=pika.BasicProperties(
                    delivery_mode=2,  # Make message persistent
                )
            )
        except Exception as e:
            logging.error(f"Error publishing message: {e}")

    def close(self):
        if self._connection and self._connection.is_open:
            logging.info("Closing RabbitMQ connection.")
            self._connection.close()

publisher = RabbitMQPublisher()
