docker compose down

# Build the images for the router and the three executors
docker compose build

# Create and start the containers
docker compose up -d

docker compose ps