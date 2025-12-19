import csv
from io import StringIO

class MySelectQuery:

    def __init__(self, csv_data):
        
        self.header = []
        self.rows = []

        file = StringIO(csv_data)
        reader = csv.reader(file)
        
        for row in reader:
            if not self.header:
                self.header = row
                continue
            self.rows.append(row)

    def where(self, column_name, criteria):
        
        if column_name not in self.header:
            return []
        
        header_id = self.header.index(column_name)
        result =[]

        for row in self.rows:
            if row[header_id] == criteria:
                result.append(",".join(row))
        return result
       

# if __name__ == "__main__":
#     csv_string = (
#         "name,year_start,year_end,position,height,weight,birth_date,college\n"
#         "Alaa Abdelnaby,1991,1995,F-C,6-10,240,'June 24, 1968',Duke University\n"
#         "Zaid Abdul-Aziz,1969,1978,C-F,6-9,235,'April 7, 1946',Iowa State University\n"
#         "Kareem Abdul-Jabbar,1970,1989,C,7-2,225,'April 16, 1947','University of California, Los Angeles\n"
#         "Mahmoud Abdul-Rauf,1991,2001,G,6-1,162,'March 9, 1969',Louisiana State University\n"
#     )

#     Output_data = MySelectQuery(csv_string)
#     print(Output_data.where("name", "Alaa Abdelnaby"))
#     # print(Output_data.where("name","Andre Brown"))
#     # print(Output_data.where("year_start","1991"))