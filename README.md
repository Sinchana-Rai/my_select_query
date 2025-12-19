# Welcome to My Select Query
***
## My Select Query	
Submit directory	ex00
Submit file	my_select_query*
Languages	It needs to be completed in the language you are working on right now. If you are doing Bootcamp Javascript, then javascript (file extension will be .js). If you are doing Bootcamp Ruby, then Ruby (file extension will be .rb). It goes the same for Python, Java, C++, Rust, ...
Description
Create a class MySelectQuery.
Your constructor will receive a CSV content (as a string), first line will be the name of the column.

Example:

"name,year_start,year_end,position,height,weight,birth_date,college\nAlaa Abdelnaby,1991,1995,F-C,6-10,240,'June 24, 1968',Duke University\nZaid Abdul-Aziz,1969,1978,C-F,6-9,235,'April 7, 1946',Iowa State University\nKareem Abdul-Jabbar,1970,1989,C,7-2,225,'April 16, 1947','University of California, Los Angeles
Mahmoud Abdul-Rauf,1991,2001,G,6-1,162,'March 9, 1969',Louisiana State University\n"
It will be prototyped:

constructor(csv_content)

Implement a where method which will take 2 arguments: column_name and value. It will return an array of strings which matches the value.

It will be prototyped:

where(column_name, criteria)

Our examples will use these CSV Nba Player Data Nba Players Nba Seasons Stats

Example00

Input: "name" && "Andre Brown"
Output: ["Andre Brown,2007,2009,F,6-9,245,birth_date,May 12, 1981,'DePaul University'"]


## Task
Program should implement a where method which will take 2 arguments: column_name and value and return an array of strings which matches the value.

## Description
the class reads the csv string and converts the string to header and rows and the where function definition reads the header
## Installation
TODO - How to install your project? npm install? make? make re?

## Usage
TODO - How does it work?
```
./my_project argument1 argument2
```

### The Core Team


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
