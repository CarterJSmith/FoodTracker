# Overview

The goal of this project was to explore and deepen my understanding of the Django web framework while applying it to real-world problems. By building a functional web application, I was able to practice key software engineering skills such as database modeling, dynamic content rendering, and user authentication.

FoodTracker is a web application designed to help users track food usage and costs efficiently. It allows employees to log food items and quantities used, while admins can view detailed reports and manage records. This project demonstrates practical skills in creating a full-stack web application using Python, Django, HTML, and CSS.

**Install and Setup**

* Clone Repo
    * git clone https://github.com/CarterJSmith/FoodTracker.git
    * cd FoodTracker
* Install dependencies
    * python -m venv env
    * source env/bin/activate   (On Windows: env\Scripts\activate)
    * pip install -r requirements.txt
* Run database migrations
    * python manage.py migrate
* Start the development server
    * python manage.py runserver

*****
**Default Users**

Admin / Super User
* Username: Admin
* Password: 1234

Manager
* Username: Manager
* Password: 1234

Employee
* Username: Employee
* Password: 1234

I developed this application after learning about a restaurant kitchen that was tracking and managing their daily food usage manually on paper. Eventually, they transfer their records into Excel to generate reports, which is time-consuming and prone to errors. This program aims to streamline and automate this process.

[Food Tracker Demo Video](https://www.youtube.com/watch?v=rbmi-FLXaTc)

# Web Pages

***Login Page***

The login page is the entry point of the application. Users enter their credentials to access the system. Depending on the user role (employee or admin/manager), the application routes them to the appropriate dashboard. This page dynamically validates user credentials and reroutes back to the login page for invalid logins.

***Admin Dashboard***

The admin dashboard provides an overview of the kitchen’s food usage. Admins and managers can see summaries of total usage, costs, and reports. The page dynamically pulls data from the database to display up to date usage and a list of logged items. From here, admins can navigate to add new items, edit existing ones, or generate detailed reports.

**Add Item & Edit Item Pages**

Employees can add new food items while Admins can add or edit existing entries. These pages dynamically populate forms with either blank fields (for adding) or existing data (for editing). Changes are saved directly to the database, ensuring that the inventory and usage logs remain current.

***Generate Report Page***

This page allows admins to create detailed reports of food usage costs. The reports are dynamically generated from the database, calculating total cost spent.

# Development Environment

This project was entirely completed using VScode and the built in browser console.

* Python
* Django Framework
* HTML
* CSS

# Useful Websites

* [Djagno Documentation](https://docs.djangoproject.com/en/6.0/)
* [TutorialsPoint Djagno](https://www.tutorialspoint.com/django/index.htm)

# Future Work

* Custom Date Range for Reports
    * Allow admins to select a beginning and ending date when generating reports
* Track Item Creation
    * Keep a record of which user added or edited each food item, improving accountability and tracking changes over time.
* Manager Controlled Employee Accounts
    * Enable managers to create and manage employee logins directly within the system, streamlining user management and access control instead of relying solely on Django’s default user management.

# AI Disclosure
While developing, I used AI (GPT-5 & Gemini 3 Thinking) as a learning tool and guide. The AI helped answer general questions about Django, web development concepts, best practices, and troubleshooting, acting like a virtual teacher.

The focus of this project was developing a Django web application. All code, project design, and implementation decisions including models, views, templates, user roles, and dynamic functionality were created and implemented independently. The HTML and CSS styles were generated with AI assistance (Gemini 3 Thinking.) AI was not used for any Python code or backend functionality.