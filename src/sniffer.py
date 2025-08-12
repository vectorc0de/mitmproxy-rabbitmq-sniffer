import json
import logging
from mitmproxy import http, ctx
from src.rabbitmq_publisher import publisher

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class RabbitMQSweeper:
    def response(self, flow: http.HTTPFlow):
        if not flow.response or not flow.response.content:
            return

        content_type = flow.response.headers.get("content-type", "")
        if not any(text_type in content_type for text_type in ["text/html", "application/json", "text/plain"]):
            return

        try:
            body = flow.response.get_text(strict=True)
        except UnicodeDecodeError:
            logging.warning(f"Could not decode content from {flow.request.pretty_url}")
            return

        data = {
            "url": flow.request.pretty_url,
            "method": flow.request.method,
            "status_code": flow.response.status_code,
            "content_type": content_type,
            "content": body
        }

        message = json.dumps(data, indent=2, ensure_ascii=False)

        ctx.log.info(f"Captured: {data['url']} -> Sending to RabbitMQ")
        publisher.publish(message)

    def done(self):
        logging.info("Shutting down addon and closing RabbitMQ connection.")
        publisher.close()

addons = [
    RabbitMQSweeper()
]
