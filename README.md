# URL Shortener (Docker + Flask + Redis)

## Overview
This project is a simple URL shortener service built with Flask and Redis, containerized using Docker.

Users can paste a long URL and receive a shortened link that redirects to the original URL.

## Architecture

Browser
   |
Flask Web App (Docker)
   |
Redis (Docker)

## Tech Stack

- Python (Flask)
- Redis
- Docker
- Docker Compose

## Run the project

Clone the repo:

git clone https://github.com/ChandruS1/url-shortener-docker.git

Go to the project folder:

cd url-shortener-docker

Run the containers:

docker compose up --build

Open the application:

http://localhost:5000

## Features

- Shorten long URLs
- Redirect short links
- Redis datastore
- Multi-container architecture using Docker Compose