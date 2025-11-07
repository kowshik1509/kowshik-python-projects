User Logout API

Overview

This Flask REST API endpoint is used for handling user logout functionality. It checks the user’s login details, confirms whether the user is currently active, and then updates the logout status and logout time in the database once the user logs out successfully.

Process Flow

First, the user sends a logout request containing their username and password.

Next, the server receives the request and validates the user credentials. It takes all the user details from the user authentication table and compares the username and password sent by the user with the data stored in the database.

If the entered credentials are correct, the server identifies the correct user identification number and updates the login transaction table. During this update, the system records the logout time as the current date and time and changes the user’s status from active to inactive. After this update is complete, the server confirms that the logout process has been successful and sends back a message to indicate that the user has logged out successfully.

If the credentials are incorrect, there are two possible situations.
The first situation is when the username exists but the password is incorrect. In this case, the system returns a message stating that the user exists but the login failed because of a wrong password.
The second situation is when the username itself does not exist in the system. In this case, the system returns a message stating that the user or password was not found.

Technologies Used

This API is developed using the Python programming language with the Flask and Flask RESTful frameworks. It also uses the pandas library for data handling. The data is stored and retrieved from a MySQL database. Logging and datetime modules are used to record events and manage date and time operations within the application.