# Life-Worth
#### Video Demo:  <URL https://youtu.be/Ki0H-ul_dko>
#### Description: A web application used to track the total earning, total expenses and net worth of a user throughout their lifetime.

Hello, my name is Miro Or Kam Fat and I’m from Mauritius. My cs50 project is called Life-Worth. It’s a web application made using Python and Flask. Its basic purpose is to track the total earnings, total expenses and net worth of an individual during their whole lifetime.

### Website description
When you run my application you’ll be brought to the login page. If you are not registered you can go to the sign-up page from the navigation bar. On the sign-up page, you have to confirm your password by entering it twice. All basic authentication has been implemented for the username and password. If the input is not correct in a way, the user will be notified by a closable pop-up. If everything is in order the user will be logged in automatically after signing up and the new user will be registered. The authentication will of course work for the login page too.

Once logged in, you’ll be brought to the index page where I give a brief description of me and the project. And from the navigation bar, you will be able to go to the different pages of the website. On the transaction page, you’ll find two cards, one named Earning and the other Expense. Here you can add your transactions and their respective details. The form has been made to handle the correct input of data such as positive integers. A pop-up will appear if data is not entered correctly and it will tell the user what went wrong accordingly. Transaction can be entered one at a time and the respective buttons will submit only data entered in their respective cards.

Now on the History page. It simply displays the transaction history of the user, with red as expenses and green as earnings. On the Assets page, you will find the Total earnings, Total expenses and worth of the user. The values are calculated from the user’s transactions. You’ll also find on the navigation bar the username of the current user being displayed. I implemented this small feature because I didn’t want users to be logged out if they hadn’t intentionally done so, therefore users can know under which username they are logged in, when they open the site another time. In that sense, users don't have to log in every time they need to use the website.

### Code description
Now for the coding part of my project, in the website folder, you’ll find the static folder, where all the images and favicon that I have used for the project are. There is also the style.css file which contains all the styling specifications of my website. You’ll find my database named resources.db where all the information of my application is stored. In the templates folder, you’ll find all the html files for my website where the layout.html file is the main formatting html.

The main.py file contains the code that creates the web application and the file that must be run to start the application. In __init__.py, I defined the function create_app from main.py. I also configured my database. For this project, I decided to use sqlalchemy instead of sqlite3 to handle my database. When I was doing some research, I found slqalchemy to be more easy to organize and I personally find it less messy. Also in __init__.py, I set up the login manager for my application.

Onto models.py, there you’ll find the code to define and create the tables in my database. The Users table keeps data about the different users. The Assets table stores the worth information of each user. And finally the Transaction table stores information about each transaction to be able to display the transaction history. The auth.py contains all the pieces of code to handle the authentication part of my application. There the functions, log-in, sign-up and log-out are defined and the appropriate conditionals are set. On the views.py file, I handle all the functions in the app when the user is already logged in. Here I handle the transactions being entered and how it change information in my database. The basic arithmetic of the Life-worth is also found here.

### Design Choices
I decided to use Python and Flask as they are easy to implement. I’m a beginner in coding and programming so I thought it would be more appropriate. Also, Python gives a lot of possibilities to my application while not complicating things in the syntax. Throughout the website, I used CSS and Bootstrap to style my website and add certain features. I was more familiar with CSS so I chose this styling language. And bootstrap has so many useful assets that I couldn’t exclude it from my project.

Throughout the project, I wanted my error messages to be more discrete. So instead of displaying a whole error page, I would implement pop-ups that notify the user about errors. I also added success pop-ups to tell the users if certain actions within the app were successful.

I hope that you enjoy my project
This was Life-Worth!