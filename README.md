# Fyre-App-Backend

Backend for the Fyre Talent HUB app

## Prerequisites

Before you begin, ensure you have met the following requirements:

- **Python**: Download and install Python from [python.org](https://www.python.org/downloads/).
- **Pip**: Pip is included with Python. You can verify the installation by running `pip --version` in your terminal.
- **Docker**: Download and install Docker from [docker.com](https://www.docker.com/products/docker-desktop).
- **PostgreSQL**: Download and install PostgreSQL from [postgresql.org](https://www.postgresql.org/download/).

## Setting Up the Project Locally

1. **Clone the repository**:

   ```sh
   git clone https://github.com/yourusername/Fyre-App-Backend.git
   cd Fyre-App-Backend
   ```

2. **Create and activate a virtual environment**:

   ```sh
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the dependencies**:

   ```sh
   pip install -r requirements.txt
   ```

4. **Set up the environment variables**:

   Create a `.env` file in the root of the project and add the following:

   ```properties
   POSTGRES_DB=FyreDB
   POSTGRES_USER=Postgres
   POSTGRES_PASSWORD=Postgres
   ```

5. **Run the migrations**:

   ```sh
   python manage.py migrate
   ```

6. **Create a superuser**:

   ```sh
   python manage.py createsuperuser
   ```

7. **Run the development server**:

   ```sh
   python manage.py runserver
   ```

The application will be available at `http://localhost:8000`.

## Running the Project with Docker

1. **Build the Docker containers**:

   ```sh
   docker-compose build
   ```

2. **Run the Docker containers**:

   ```sh
   docker-compose up
   ```

   The application will be available at `http://localhost:8000`.
