**A Love Calulator**

The Love Calculator will take two names as input and calculate their compatibility. The calculator uses a predefined algorithm to assign a numerical value to each letter of their names and then sums up the values to calculate a score. The score indicates how compatible the two individuals might be regarding romantic relationships, with higher scores indicating a better chance of a successful relationship. We will assign each letter a numerical value and then sum up the values to get a score.

**Technology Stack**
•	Frontend/ Backend: HTML, Python and Flask
•	Containerization: Docker
•	Orchestration: Docker Compose

**Project Structure**


<img width="350" height="128" alt="tree" src="https://github.com/user-attachments/assets/bdaf4c31-661e-4237-84de-1950c7af22b0" />


**Docker Hub Image**
The app Docker image is published on Docker Hub:

<img width="947" height="533" alt="dockerhub" src="https://github.com/user-attachments/assets/948454b4-2cc7-428b-9e7e-365fc2b0b6c2" />

Repository: mubeedon/love
Image tag: v1
Pull the image using:
docker pull mubeedon/love:v1

**Requirements**
•	Docker Engine
•	Docker Compose
•	A web browser

**Run the Application**
1.	Clone the project repository:
git clone https://github.com/Mubeedon01/Love-calculator
cd Love-calculator
2.	Build and start the application:
docker compose up -d --build
<img width="622" height="505" alt="docker compose build " src="https://github.com/user-attachments/assets/d866fe46-0c9f-4cfe-9c0d-b5e335a01610" />


4.	Check the running containers:
docker compose ps
5.	Open the application in your browser:
http://localhost:5000


<img width="944" height="504" alt="love calculator web ui" src="https://github.com/user-attachments/assets/976b520b-0691-4ac8-ae47-e2b910059a07" />


**Persistent Database Storage**

<img width="548" height="366" alt="docker volume" src="https://github.com/user-attachments/assets/f0c8b208-edaa-4a85-8c50-4dcf4f3d1d11" />


•	The Volume (love_data): Docker creates a permanent storage folder on your host machine.
•	The Mount (love_data:/app/data): Connects that permanent host folder to the /app/data folder inside the container.
•	The Result: When app.py saves history.db to /app/data, it writes directly to your host machine. Even after docker compose down, a new container reconnects to love_data and keeps all your saved matches.
To list Docker volumes:
**docker volume ls**
<img width="548" height="366" alt="docker volume" src="https://github.com/user-attachments/assets/2ddd8805-6993-42d0-abcf-c470164d3786" />

Important: Running docker compose down without -v preserves the named volume. Do not use docker compose down -v if you want to keep your database data.

**Useful Docker Commands**
Check running services:
docker compose ps

View application logs:
docker compose logs

Restart the services:
docker compose restart

Stop the services without deleting database data:
docker compose down

Start the services again:
docker compose up -d

Health Check
http://localhost:5000/health

A healthy application returns:
{"status":"healthy"}

**Author**
Love-calculator project by mubeedon.
Credits to headinthecloouds for the sourcecode
