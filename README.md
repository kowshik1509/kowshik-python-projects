Overview

This repository contains multiple Python projects built using the Flask framework and Flask RESTful extension. Each project demonstrates the use of REST APIs for handling different backend operations such as user authentication, login, logout, and data processing. The main goal of this repository is to show how backend systems work using Flask, databases, and API structures that can be connected with frontend applications.

The repository includes programs for user login validation, user logout management, and other backend API examples. These programs are written in Python and use Flask RESTful to build APIs that can communicate between users and databases.

Functionality

The repository mainly focuses on user authentication and backend logic.
It allows users to log in and log out securely using their credentials. When a user logs in, the server validates the username and password. If the credentials are correct, the system marks the user as active and records the login time in the database. When the user logs out, the system verifies the user again, updates the logout time, and changes the user status to inactive.

Each API returns clear messages depending on the situation.
If the credentials are correct, the user is successfully logged in or logged out.
If the credentials are wrong or the user does not exist, the server returns a message indicating that the user was not found or the password was incorrect.

Structure

The repository is organized into folders, and each folder contains a different Flask project.
Every project includes a main application file, configuration files, and a requirements file that lists all necessary dependencies.
Each project also has a README that explains what the program does and how it works.

Database

The projects use a MySQL database to store user information such as usernames, passwords, login times, logout times, and current status. Two main tables are used: one for user authentication and one for login transactions. The authentication table stores user details, and the transaction table keeps track of when users log in and log out.

Technologies Used

The entire repository is built with Python as the core programming language.
Flask and Flask RESTful are used for developing the APIs.
Pandas and NumPy libraries are used for handling and processing data.
MySQL is used as the database for storing user information.
The logging module is used for tracking activity and recording important system information.
Datetime is used for managing login and logout times.

Purpose

The purpose of this repository is to provide a practical understanding of how backend APIs work. It helps developers and learners understand how user authentication systems are designed and how data is managed through APIs. It can be used as a reference for developing larger backend applications or integrating backend logic into full stack projects.

Summary

In simple terms, this repository shows how to build backend applications that allow users to log in and log out securely, manage their sessions, and handle data using Flask REST APIs and a MySQL database. It demonstrates both the logic and structure needed to build real-world backend systems in Python.
