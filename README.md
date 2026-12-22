# Zootopia API

A Python learning project that retrieves animal information from the API Ninjas Animals API and generates a local HTML page.

## How it works

- `data_fetcher.py` handles API requests.
- `animals_web_generator.py` prompts for an animal name and renders the response using `animals_template.html`.
- The generated page, `animals.html`, displays animal names, diet, location and taxonomic class.

The project demonstrates REST API integration, separation of data retrieval and presentation, environment variables, and HTML generation.

## Getting started

1. Clone the repository and enter its folder.
2. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Obtain an API key from [API Ninjas](https://api-ninjas.com/api/animals). Create a local `.env` file:

   ```dotenv
   API_KEY=your_api_key_here
   ```

4. Run:

   ```bash
   python animals_web_generator.py
   ```

5. Enter an animal name (e.g. `lion`) and open the generated `animals.html` in your browser.

Keep your API key private. Never commit your `.env` file. Requests have a timeout; missing credentials, failed requests and empty search results are distinguished. Search terms and returned text are escaped in generated HTML.

## Status

Educational project, not a hosted service. The API requires a valid key and internet access; the generated HTML file is local.
