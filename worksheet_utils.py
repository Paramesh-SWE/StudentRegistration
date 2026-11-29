import questionary
from database import sheet
from utils import input_validation
import config
import os

worksheets = [ws.title for ws in sheet.worksheets()]

def worksheet_settings():
    os.system("cls" if os.name == "nt" else "clear")
    options = ["1. Add new database", "2. Resize existing database", "3. Delete database","4. Cancel"]
    inp = questionary.select("Please select any of the action:", options).ask()
    
    if inp == "1. Add new database":
        title = input_validation("Please enter the Database title", str, 3, 12).capitalize()
        rows = input_validation("Please enter the rows count", int, 10, 1000)
        cols = input_validation("Please enter the column count", int, 2, 20)
        
        new_worksheet = sheet.add_worksheet(title = title, rows = rows, cols = cols)
        os.system("cls" if os.name == "nt" else "clear")
        header_cols = []
        
        for column in range(cols):
            header = input_validation(f"{column+1}.COLUMN HEADER NAME", str, 3, 10).capitalize()
            header_cols.append(header)
        
        new_worksheet.insert_row(header_cols, index=1)
        new_worksheet.format(f"A1:C{cols}", config.header_format)
        new_worksheet.format(f"A2:C{rows}", config.body_format)
        
        os.system("cls" if os.name == "nt" else "clear")
        print(f"\nNew Database '{title}' is created successfully, please check your spreadsheet!")
        
        return
            
        
    elif inp == "2. Resize existing database":
        inp = questionary.select("Please select any of the worksheet to resize:", worksheets).ask()
        worksheet = sheet.worksheet(inp)
        
        rows = input_validation(f"Please enter how many rows you need extra [Existing Rows: {worksheet.row_count}]", int, 10, 1000)
        cols = input_validation(
        f"Please enter how many columns you need extra [Existing Columns (Excluding Headers): {worksheet.col_count}]", int, 1, 20) 

        os.system("cls" if os.name == "nt" else "clear")
        
        worksheet.resize(rows = rows + worksheet.row_count,cols = cols + worksheet.col_count)
        
        for column in range(cols):
            col_name = input_validation(f"{column+1}. NEW COLUMN HEADER NAME", str, 3, 10).capitalize()
            headers = worksheet.row_values(1)
            next_col = len(headers) + 1
            worksheet.update_cell(1,next_col,col_name)
            
        print(f"\nDatabase '{worksheet.title}' is resized successfully, please check your spreadsheet!")
        
        return
    
    elif inp == "3. Delete database":
        inp = questionary.select("Please select any of the worksheet to resize:", worksheets).ask()
        sheet.del_worksheet(sheet.worksheet(inp))
        print(f"\nDatabase '{inp}' is deleted successfully, please check your spreadsheet!")
        return
    
    else:
        return 
    
    
if __name__ == "__main__":
    worksheet_settings()
    