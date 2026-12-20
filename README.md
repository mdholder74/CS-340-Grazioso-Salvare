# Grazioso Salvare Rescue Dog Dashboard

**Author:** Moe Holder
**Course:** CS 340 – Client/Server Development
**Date:** 12/20/2026

## Overview

This project is a data dashboard built for Grazioso Salvare, a company that trains rescue dogs. It pulls Austin Animal Center (AAC) shelter outcomes data from a MongoDB database and helps identify dogs that are good candidates for different types of rescue training: water rescue, mountain/wilderness rescue, and disaster/individual tracking.

## Features

- **Interactive data table** of shelter animals that can be filtered by rescue type
- **Geolocation map** (Leaflet) showing where the selected animals are located
- **Charts** summarizing the filtered data
- **Reusable Python CRUD module** (create, read, update, delete) that connects the dashboard to MongoDB

## Technologies Used

- Python
- MongoDB (with indexes on breed and outcome type)
- Dash and Dash Leaflet
- Pandas
- Jupyter Notebook / Codio

## Project Structure

| Item | Description |
| --- | --- |
| CRUD module | Python class for MongoDB operations (Project One) |
| Dashboard code | Dash application that uses the CRUD module (Project Two) |
| Screenshots | Images of the working dashboard |
| `README.md` | Project description and written reflections |

## How to Run

1. Import the AAC outcomes CSV into MongoDB (`aac.animals`).
2. Update the connection settings in the CRUD module.
3. Run the dashboard notebook and open the Dash app in your browser.

---

## Reflections

### 1. How do you write programs that are maintainable, readable, and adaptable?

I focused on writing small blocks of code at a time, with each block serving a single purpose. I also made sure to include good comments to remind myself what the code does and help other developers understand the purpose of each block.

For the Grazioso Salvare project, I kept the database logic in one module and created a separate method for each MongoDB operation, such as create, read, update, and delete. Each method has a descriptive name and includes clear error-handling code to help prevent the program from crashing.

In the dashboard section of the project, I was able to import the CRUD methods from my module and use them in the dashboard. This meant the database operations did not have to be written directly into the dashboard code. As a result, the dashboard module could focus on the user interface and how the information is displayed.

Overall, the advantage of creating maintainable, readable, and adaptable code is that developers can reuse database logic across multiple sections of an application, such as the DataTable, filters, charts, and map. Also, when changes are needed, they can be made in one place rather than in multiple areas of the application. In the future, there is an opportunity to introduce a REST API and expand the dashboard to support additional functionality.

### 2. How do you approach a problem as a computer scientist?

I start by understanding the problem and identifying any documentation I can reference. For example, I review the client's requirements to make sure I understand their actual needs, along with the technology and tools required. Next, I plan out the process using a flowchart so I can think through the design and how everything will work together. Then, I break the problem into smaller parts.

For the Grazioso Salvare project, this meant reviewing the Dashboard Specifications Document and determining the purpose of the project, the problem that needed to be solved, and the possible solution. For example, I was able to identify which dogs fit each rescue type (water, mountain/wilderness, and disaster/tracking) and what information the dashboard needed to display.

For this project, I had to take the time to understand the code. This included understanding the imports needed and what each one provided, designing the database, building the CRUD layer, and then building the dashboard on top of it. I tested each part before moving on to make sure everything integrated with the new code as expected.

This project differed from earlier courses because I had to build the CRUD module and create queries to interact with MongoDB. I also worked with new technologies and components that I was not as familiar with, such as Python and Dash.

For future client database projects, I would consider designing the database structure and indexes around the actual query patterns to improve performance. For example, I could create a compound index using `breed` and `outcome_type` if those fields are frequently used together in database queries.

### 3. What do computer scientists do, and why does it matter?

Computer scientists solve real-world problems for companies and individuals by designing solutions that address their needs. They can also turn raw data into useful information that companies and individuals can use for professional or personal purposes.

In reference to the Grazioso Salvare project, the company wanted a way to easily identify animal breeds based on specific attributes to support its mission. The dashboard I created uses the CRUD module and a well-structured database, allowing the system to grow as the company's needs change.

The dashboard allows the company to filter animals by rescue type, see a breakdown of the data, and view animal locations on a map. This allows the company to make better decisions when planning and better predict how many animals may be suitable for training. Ultimately, this can help them identify suitable candidates for training faster, make better decisions, and spend more time focused on their mission.
