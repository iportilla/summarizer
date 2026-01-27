IMAGE_NAME = summarizer-app
CONTAINER_NAME = summarizer-container
PORT = 5050

.PHONY: help build run stop clean logs up down restart

help:
	@echo "Available commands:"
	@echo "  make build      - Build the Docker image"
	@echo "  make run        - Run the container using docker run (uses .env)"
	@echo "  make up         - Start the application using docker-compose"
	@echo "  make down       - Stop the application using docker-compose"
	@echo "  make stop       - Stop and remove the container"
	@echo "  make restart    - Restart the container"
	@echo "  make logs       - Show container logs"
	@echo "  make clean      - Stop container and remove image"

build:
	docker build -t $(IMAGE_NAME) .

build-nocache:
	docker build --no-cache -t $(IMAGE_NAME) .

run: stop
	docker run -d -p $(PORT):$(PORT) --name $(CONTAINER_NAME) --env-file .env $(IMAGE_NAME)
	@echo "App running at http://localhost:$(PORT)"

up:
	docker-compose up -d
	@echo "App running at http://localhost:$(PORT)"

down:
	docker-compose down

stop:
	docker stop $(CONTAINER_NAME) || true
	docker rm $(CONTAINER_NAME) || true

restart: stop run

clean: stop
	docker rmi $(IMAGE_NAME) || true

logs:
	docker logs -f $(CONTAINER_NAME)