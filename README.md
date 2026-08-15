\# AI Engineer Data Collection Task



\## Project Overview



This project collects and validates AI-related data from multiple online sources.



The project contains crawlers for:



\- Research Papers

\- AI News

\- AI Jobs

\- Startups

\- AI Products



The collected data is stored as CSV files inside the `data/` directory.



\---



\## Project Structure



AI\_Engineer\_Task/

│

├── architecture.pdf

├── data/

│   ├── jobs.csv

│   ├── news.csv

│   ├── products.csv

│   ├── research\_papers.csv

│   └── startups.csv

│

├── src/

│   └── crawler/

│       ├── jobs\_crawler.py

│       ├── news\_crawler.py

│       ├── product\_crawler.py

│       ├── research\_paper\_crawler.py

│       ├── startup\_crawler.py

│       └── github\_enricher.py

│

├── .env

├── .gitignore

└── README.md



\---



\## Dataset Summary



| Dataset | Records |

|---|---:|

| Research Papers | 1000 |

| AI News | 175 |

| AI Jobs | 7 |

| Startups | 862 |

| AI Products | 1000 |



\---



\## Data Sources



\### Research Papers



Research paper records were collected and stored in:



data/research\_papers.csv



The dataset contains:



\- Title

\- Authors

\- Paper URL

\- GitHub URL

\- GitHub Stars

\- Published Date

\- Source Name

\- Collection Timestamp



\### AI News



AI news articles were collected from Google News RSS feeds using Artificial Intelligence and Machine Learning related queries.



Output:



data/news.csv



The dataset contains:



\- News title

\- Source name

\- Source URL

\- Published date

\- Collection timestamp



\### AI Jobs



AI-related job postings were collected from multiple job sources.



Sources include:



\- Remote OK

\- Himalayas

\- Jobicy

\- We Work Remotely

\- Arbeitnow



Output:



data/jobs.csv



The final validated dataset contains 7 AI job records.



Each job record contains:



\- Company

\- Role

\- Date

\- Remote status

\- Role family

\- Source name

\- Source URL

\- Collection timestamp



Duplicate records are removed using the source URL.



\### Startups



Startup records were collected and stored in:



data/startups.csv



Total collected records:



862



\### AI Products



AI product and tool records were collected from Noxilo category pages.



Multiple category pages and pagination were processed to collect product records.



Output:



data/products.csv



Total collected records:



1000



Duplicate product URLs were removed during validation.



\---



\## Data Validation



Each dataset was validated for:



\- Required fields

\- Empty values

\- Duplicate URLs

\- Record types

\- Number of records



\### Research Papers



Rows: 1000



Duplicate paper URLs: 0



Duplicate titles: 0



Record type: RESEARCH\_PAPER



\### AI News



Rows: 175



Duplicate URLs: 0



Duplicate titles: 0



Record type: NEWS



\### AI Jobs



Rows: 7



Duplicate URLs: 0



Record type: JOB



\### AI Products



Rows: 1000



Duplicate URLs: 0



Empty product names: 0



Record type: PRODUCT



\---



\## Deduplication



Duplicate records are removed using unique source URLs.



Example:



df.drop\_duplicates(

&#x20;   subset=\["source\_url"],

&#x20;   inplace=True

)



This prevents the same source page from appearing multiple times in the final dataset.



\---



\## AI Job Filtering



The job crawler applies AI-related keyword filtering to identify relevant roles.



Examples of AI-related roles include:



\- AI Engineer

\- Machine Learning Engineer

\- Data Scientist

\- Computer Vision Engineer

\- AI Operations

\- AI Researcher

\- LLM Engineer

\- Generative AI roles



Generic job roles are excluded when the job title itself is not AI-related.



\---



\## Product Collection



The product crawler handles category pages and pagination.



Example categories include:



\- AI Productivity Tools

\- AI Text Generators

\- AI Image Generators

\- AI Audio Generators

\- AI Code Generators

\- AI Fun

\- AI Art Generators

\- Image to Video

\- Video Editing

\- AI Voice Generator

\- Text to Video

\- Text to Speech



Pagination was used to collect a larger number of product records.



\---



\## Project Architecture



The project architecture is provided separately in:



architecture.pdf



The architecture describes the data collection workflow and crawler components.



\---



\## How to Run



\### 1. Create virtual environment



python -m venv venv



\### 2. Activate virtual environment



.\\venv\\Scripts\\Activate.ps1



\### 3. Install dependencies



pip install -r requirements.txt



\### 4. Run individual crawlers



Research papers:



python src/crawler/research\_paper\_crawler.py



News:



python src/crawler/news\_crawler.py



Jobs:



python src/crawler/jobs\_crawler.py



Products:



python src/crawler/product\_crawler.py



Startups:



python src/crawler/startup\_crawler.py



\---



\## Output



All final datasets are stored in:



data/



The main output files are:



data/research\_papers.csv



data/news.csv



data/jobs.csv



data/products.csv



data/startups.csv



\---



\## Technologies Used



\- Python

\- Pandas

\- Requests

\- BeautifulSoup

\- Feedparser

\- Selenium

\- CSV

\- Web Scraping

\- RSS Feeds



\---



\## Limitations



\- Data availability depends on the source websites.

\- Some sources may not provide records during a particular collection window.

\- Website structure changes may require crawler updates.

\- Job availability is time-sensitive.

\- Some fields may depend on information provided by the source.



\---



\## Conclusion



The project successfully collects, structures, deduplicates, and validates AI-related information across research papers, news, jobs, startups, and AI products.



The final datasets are stored in CSV format and can be used for further analysis, search, ranking, or AI-based applications.

