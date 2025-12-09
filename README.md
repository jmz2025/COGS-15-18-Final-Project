# COGS-15-18-Final-Project
My two final projects! This is the programming/statistical analysis half of my Profanity experiment.

# General Information
-------------------
Updated 12-8-2025
This coding project was created in order to process the data for a simple experiment I ran for COGS 15 and run a T-test. As such, I used primarily data-analysis adjacent libraries, such as PANDAS, NumPy, and math. The experiment, in very short terms, was a survey taken by 15 English-only speaking or almost English-only speaking students who tried to guess what words were profane from a long list of foreign language words. 

To read more about my COGS 15 experiment, please feel free to read my report, included in these files. Otherwise, please feel free to email me for additional details. 

Special thanks to Sean Pellicciarini and Violet Wu for helping me with troubleshooting and understanding the T-test!


About Me:

Name: June Zhang

Email: jmzhang@ucsd.edu

Class this is for: COGS 18


# LICENSE/Access Information
--------------------------
Feel free to use or reference my work (if you do, I don't know why you would... I am not a talented programmer) WITH CREDIT by linking my github page on your project(s). 


# Data & File Overview
--------------------
This project was completed entirely in JupyterNotebooks with the pre-installed modules NumPy, PANDAS, and Scipy. 

Main.ipynb

The main notebook that includes my active calculations on finding the necessary data to run a T-test. The two Paired T-tests I ran are also both included in this notebook.


Process.ipynb

This notebook contains my first prototypes for this project, including attempts at using OOC instead of PANDAS and alternative functions I wrote that worked, but ultimately was scrapped for various reasons. Various labels and markdown cells are included in order to illustrate the process of creating Main.ipynb.


COGS 15 Final Project Data.xlsx

Exported data from Google Forms organized into a dataframe-able excel sheet. Before I exported this sheet, I converted the answers the participants chose into binary (1 for Profane, 0 for Not Profane).  

Mojule.py 
A custom module that includes a function I wrote that sums up values of a dataframe.

test_Mojule.py
A test module file compatible with Pytest for ensuring my Mojule function works.
