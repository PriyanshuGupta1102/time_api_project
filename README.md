# Time.com Latest Stories API - Coding Assignment

This project is a simple web API built in Python that fetches the latest 6 stories from Time.com's public RSS feed. This project was completed as a coding assignment for the internship role at Deeplogictech.

## Core Requirements Adherence

The application is built using **only the built-in standard libraries** of Python, as per the assignment's constraints. No external packages or libraries (like Flask, Requests, or BeautifulSoup) were used.

- **HTTP Server:** Implemented using the `http.server` and `socketserver` modules.
- **HTTP Client:** Implemented using the `urllib.request` module to fetch data.
- **Data Parsing:** Implemented using basic string manipulation methods (`.split()`, `.find()`).
- **JSON Handling:** Implemented using the `json` module.

## Prerequisites

- Python 3.x

## How to Run

1.  Clone this repository or download the `app.py` file to your local machine.
2.  Open a terminal or command prompt.
3.  Navigate to the directory where you saved the `app.py` file.
4.  Execute the following command to start the server:

    ```bash
    python app.py
    ```

5.  The terminal will display a message confirming that the server is running on `http://localhost:8000`.

## How to Use the API

Once the server is running, you can fetch the latest stories by making a `GET` request to the API endpoint.

1.  Open your web browser or an API client like Postman.
2.  Navigate to the following URL:

    ```
    http://localhost:8000/getTimeStories
    ```

3.  The server will respond with a JSON array containing the latest 6 stories.

### Example Response

The API will return a JSON array in the following format:

```json
[
  {
    "title": "Some Story Title From Time.com",
    "link": "https://time.com/1234567/some-story-title/"
  },
  {
    "title": "Another Story Title From Time.com",
    "link": "https://time.com/1234568/another-story-title/"
  },
  {
    "title": "A Third Story From the Feed",
    "link": "https://time.com/1234569/third-story-title/"
  },
  {
    "title": "And So On...",
    "link": "https://time.com/1234570/and-so-on/"
  },
  {
    "title": "Fifth Story Example",
    "link": "https://time.com/1234571/fifth-story-example/"
  },
  {
    "title": "The Sixth and Final Story",
    "link": "https://time.com/1234572/the-sixth-story/"
  }
]
