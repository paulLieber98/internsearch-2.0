from mcp.server.fastmcp import FastMCP
import requests

import os
from pathlib import Path
from dotenv import *

#loading HIMALAYAS API key
project_root = Path(__file__).resolve().parent.parent #cd ..
load_dotenv(project_root / ".env")
key = os.getenv("HIMALAYAS_API_KEY")

mcp = FastMCP("InternSearch") #arg = server name






#makes request to api everytime called
@mcp.tool()
def search_himalayas(query: str | None = None, employment_type: str | None = None, seniority: str | None = None, country: str | None = None, page: int = 1) -> dict: #can be str or none (and defaults to None if nothing)
    """
    makes a request to the Himilayas API. 
    inputs taking in a keyword, employment_type (ex. Intern), seniority(ex. Entry-level), country, and page for pagination

    """

    r = requests.get(
                "https://himalayas.app/jobs/api/search", #using /search for filtered search results
                params={
                    "q": query,
                    "employment_type": employment_type,
                    "seniority": seniority,
                    "country": country,
                    "page": page
                },
                headers = {
                        "Authorization": f"Bearer {key}"
                },
                timeout=15 #stop trying after 15 seconds of nothign
            )
    r.raise_for_status()

    data = r.json()

    #create a filter just to not give unnecessary data such as company logo url
    filtered = []
    for job in data['jobs']:
        filtered.append({
            "title": job.get('title'), #using .get() for everything bc if a value doesn't exist, .get() just returns None
            "companyName": job.get('companyName'),
            "employment_type": job.get('employmentType'),
            "seniority": job.get('seniority'),
            "locationRestrictions": job.get('locationRestrictions'),
            "minSalary": job.get('minSalary'),
            "maxSalary": job.get('maxSalary'),
            "currency": job.get('currency'),
            "salaryPeriod": job.get('salaryPeriod'),
            "excerpt": job.get('excerpt'),
            "applicationLink": job.get('applicationLink')
        })

    return {
            "jobs": filtered,
            "totalCount": data.get("totalCount"),
            "page": page
        }









#starts the server
if __name__ == "__main__": #guard that ensures that we start server directly rather than another file that imports it
    mcp.run(transport="stdio") #stdio for I/O communication between server/client (think of cs180 netwokring)