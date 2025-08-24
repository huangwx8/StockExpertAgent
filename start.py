import signal
from multiprocessing import Process
from config.api_key import setup_api_keys
from service.sentiment_service import app as sentiment_app
from service.tech_service import app as tech_app
from service.fundamental_service import app as fundamental_app
from service.coordinator_service import app as coordinator_app
from config.agent_config import agent_config
import uvicorn


def run_sentiment_server():
    uvicorn.run(
        sentiment_app,
        host=agent_config.get("sentiment_expert", {}).get("host", "127.0.0.1"),
        port=agent_config.get("sentiment_expert", {}).get("port", 8000),
    )


def run_tech_server():
    uvicorn.run(
        tech_app,
        host=agent_config.get("tech_expert", {}).get("host", "127.0.0.1"),
        port=agent_config.get("tech_expert", {}).get("port", 8001),
    )


def run_fundamental_server():
    uvicorn.run(
        fundamental_app,
        host=agent_config.get("fundamental_expert", {}).get("host", "127.0.0.1"),
        port=agent_config.get("fundamental_expert", {}).get("port", 8002),
    )


def run_coordinator_server():
    uvicorn.run(
        coordinator_app,
        host=agent_config.get("coordinator", {}).get("host", "127.0.0.1"),
        port=agent_config.get("coordinator", {}).get("port", 8003),
    )


if __name__ == "__main__":
    # Start processes
    sentiment_process = Process(target=run_sentiment_server)
    tech_process = Process(target=run_tech_server)
    fundamental_process = Process(target=run_fundamental_server)
    coordinator_process = Process(target=run_coordinator_server)

    sentiment_process.start()
    tech_process.start()
    fundamental_process.start()
    coordinator_process.start()

    # Graceful shutdown handler
    def shutdown_handler(sig, frame):
        print("\nShutting down child processes...")
        sentiment_process.terminate()
        tech_process.terminate()
        fundamental_process.terminate()
        sentiment_process.join()
        tech_process.join()
        fundamental_process.join()
        print("All servers stopped.")
        exit(0)

    signal.signal(signal.SIGINT, shutdown_handler)

    # Keep main process alive
    sentiment_process.join()
    tech_process.join()
    fundamental_process.join()
    coordinator_process.join()
