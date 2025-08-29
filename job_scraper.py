# Import necessary libraries
import requests
from bs4 import BeautifulSoup

# The URL of the page to scrape
URL = "https://realpython.github.io/fake-jobs/"

# Send a GET request to the URL
page = requests.get(URL)

# Parse the HTML content of the page using BeautifulSoup
soup = BeautifulSoup(page.content, "html.parser")

# Find the main container for all job listings
results = soup.find(id="ResultsContainer")

# Find all individual job posting elements
job_elements = results.find_all("div", class_="card-content")

# Filter for jobs that have "Python" in their title
python_jobs = results.find_all(
    "h2", string=lambda text: "python" in text.lower()
)

# Get the parent element for each of the python_jobs
python_job_elements = [
    h2_element.parent.parent.parent for h2_element in python_jobs
]


# Iterate over the filtered job elements and print their details
for job_element in python_job_elements:
    # Extract the job title
    title_element = job_element.find("h2", class_="title")
    # Extract the company name
    company_element = job_element.find("h3", class_="company")
    # Extract the job location
    location_element = job_element.find("p", class_="location")
    # Print the extracted information in a formatted way
    print(f"Job Title: {title_element.text.strip()}")
    print(f"Company: {company_element.text.strip()}")
    print(f"Location: {location_element.text.strip()}")
    print()
