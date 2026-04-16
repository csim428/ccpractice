# (7, 'Oscar', 'Doyle', '1995-02-02', 'South Cindy', 'VT', '04481')
# (8, 'Kelly', 'Ramos', '1997-09-12', 'South Paulmouth', 'MT', '01272')
# (9, 'James', 'Rollins', '1994-10-17', 'Lake Ricardoton', 'CA', '22420')


import sqlalchemy as db
from datetime import datetime
from dateutil.relativedelta import relativedelta
import csv

student_name = "Cayden_Simmons"

def main():
    engine = db.create_engine('sqlite:///customer.sqlite')
    connection = engine.connect()
    results = connection.execute(db.text("SELECT * FROM customer"))

    out_file = open('csimm55_assignment5.csv', 'w')
    csv_writer = csv.writer(out_file)
    
    csv_writer.writerow( [('Customer ID'), ('Name'), ('Age')], )
    
    for row in results:
        # print(row)
        # print(full_name(row[1], row[2]), age(row[3]))
        
        csv_writer.writerow( [(row[-1]), full_name(row[1], row[2]), age(row[3])])

    connection.close()
    out_file.close()

    
def full_name(fname, lname):
    return fname + ' ' + lname

def age(Y):
    dob = datetime.strptime(Y, '%Y-%m-%d')
    today = datetime.today()
    age = relativedelta(today, dob)
    return age.years 

main()