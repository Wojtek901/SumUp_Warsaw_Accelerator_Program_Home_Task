# Warsaw Beauty Salon Explorer

This project is a full-stack web application designed to collect, serve, and display data about beauty and hair salons in Warsaw. It was created as part of the SumUp Warsaw Accelerator Program Home Task.

## Technical Solution & Frameworks Used

* **Data Collection & Database:** Python (`requests`) and **SQLite**. SQLite was chosen because it provides a zero-configuration, file-based database. This ensures the reviewer can run the project out-of-the-box without needing to install or configure external database servers like PostgreSQL.
* **Backend API:** **FastAPI** (Python). Chosen for its high performance, ease of use, and out-of-the-box OpenAPI (Swagger) documentation. It handles RESTful endpoints for retrieving and updating salon data seamlessly.
* **Frontend UI:** Vanilla **HTML/CSS/JavaScript**. Since the focus was on a simple, usable interface and easy setup, a lightweight vanilla approach was used over heavy frameworks. It utilizes the Fetch API to communicate with the backend.

## How to Run the Application

Follow these steps to run the application from scratch:

**1. Prerequisites**
Make sure you have Python 3 installed on your system.

**2. Install Dependencies**
Open your terminal and run:
`pip install -r requirements.txt`

**3. Database Initialization (Optional - DB is pre-populated)**
If you want to fetch fresh data, you can run the following scripts. *(Note: You will need to insert your own Google Places API key in `scraper/fetch_data.py`)*.
* Run `python scraper/setup_db.py` to create the SQLite schema.
* Run `python scraper/fetch_data.py` to fetch data from Google Places API and populate the database.

**4. Start the Backend API**
Run the FastAPI server using Uvicorn:
`uvicorn api.main:app --reload`
The API will be available at `http://127.0.0.1:8000`. You can test the endpoints interactively via Swagger UI at `http://127.0.0.1:8000/docs`.

**5. Start the Frontend**
Simply open the `frontend/index.html` file in any modern web browser. No frontend build tools or Node.js servers are required.

## What I'd Improve With More Time

If I had more time to work on this project, I would focus on the following enhancements:
1.  **Frontend Framework:** Migrate the vanilla JS frontend to React or Next.js to better manage application state and component modularity.
2.  **Containerization:** Wrap the entire application (Backend + Frontend) in Docker and provide a `docker-compose.yml` file for an even smoother "one-click" startup experience.
3.  **Advanced Data Scraping:** Implement a background task queue (e.g., Celery) for data collection to handle larger datasets, rate limits, and automatic data refreshing.

## Important notion

In normal project I would not add a databse to repository, it should stay on servers and be connected through backend, BUT for this project this database is a part of assigment, so I am uploading it with project. Furthermore it allows easier functionalities survey, because, creating database require google api key to be created, and takes some time ro request all data, so pushing it to repository makes project evaluation easier and more convinient.