Dockerizing the app

Setup
1. Install Docker
2. Create account on Docker Hub

Step 1 - Create a Dockerfile
Step 2 - Build the docker image [docker build -t tweakster24/insurance-premium-api .]
Step 3 - Login to Docker Hub [docker login]
Step 4 - Push the image to Docker Hub [docker push tweakster24/insurance-premium-api]
Step 5 - Pull the docker image [docker pull tweakster24/insurance-premium-api]
Step 6 - Run the docker image locally [docker run -d -p 8000:8000 tweakster24/insurance-premium-api]

Uploading on AWS

1. Create an EC2 instance
2. Connect to the EC2 instance
3. Run the following commands
   a. sudo apt-get update
   b. sudo apt-get install -y docker.io
   c. sudo systemctl start docker
   d. sudo systemctl enable docker
   e. sudo usermod -aG docker $USER
   f. exit
4. Restart a new connection to EC2 instance
5. Run the following commands
   a. docker pull tweakster24/insurance-premium-api:latest
   b. docker run -p 8000:8000 tweakster24/insurance-premium-api
6. Change security group settings
7. Check the API
8. Change the frontend code