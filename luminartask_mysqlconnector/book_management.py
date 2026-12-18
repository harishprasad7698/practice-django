from mysql import connector
##database create from mysql workbench
''' create database book_managment;
use book_managment;
create table books(book_id int primary key auto_increment,
title varchar(150),
author varchar(100),
category varchar(50),
price decimal(10,2),
stock int);
'''

class DbConnect:
    def get_connection(self):
        self.connection = connector.connect(host="localhost", user="root", password="Harish@123", database="book_managment")
        return self.connection
class BookManagement(DbConnect):
    def __init__(self):
        self.connect=self.get_connection()
        self.cursor=self.connect.cursor()
    
    def get_books(self):
        try:
            query='select * from books;' 
            self.cursor.execute(query)
            books=self.cursor.fetchall()
            for book in books:
                print(book)
        except Exception as e:
            print(e)
    
    def insert_book(self):
        try:
            title=input("enter the title: ")
            author=input("enter the author: ")
            category=input("enter the category: ")
            price=float(input("enter the price: "))
            stock=int(input("enter the stock: "))
            values=(title,author,category,price,stock)
            query='insert into books(title,author,category,price,stock)values(%s,%s,%s,%s,%s)'
            self.cursor.execute(query,values)
            self.connect.commit()
            print("book inserted")
        except Exception as e:
            print(e)
            
    def search_book(self):
        try:
            id=int(input("enter the book id"))
            query='select * from books where book_id=%s'
            self.cursor.execute(query,(id,))
            data=self.cursor.fetchone()
            if data:
                print(data)
            else:
                print('book not found')
        except Exception as e:
            print(e)
            
    def update_price(self):
        try:
            book_id = int(input("Enter book id: "))
            self.cursor.execute("SELECT * FROM books WHERE book_id=%s", (book_id,))
            if self.cursor.fetchone() is None:
                print("Book not found")
                return
            price = float(input("Enter new price: "))
            self.cursor.execute("UPDATE books SET price=%s WHERE book_id=%s", (price, book_id))
            self.connect.commit()
            print(self.cursor.rowcount, "record updated")
        except Exception as e:
            print(e)
    
    def delete(self):
        try:
            book_id = int(input("Enter book id: "))
            self.cursor.execute("SELECT * FROM books WHERE book_id=%s", (book_id,))
            if self.cursor.fetchone() is None:
                print("Book not found")
                return
            query='delete from books where book_id=%s'
            self.cursor.execute(query,(book_id,))
            self.connect.commit()
            print("book deleted")
        except Exception as e:
            print(e)
    
    def books_below_500(self):
        try:
            query='select * from books where price <%s'
            self.cursor.execute(query,(500,))
            books=self.cursor.fetchall()
            if books==[]:
                print("no books found")
                return
            for book in books:
                print(book)
        except Exception as e:
            print(e)
    
    def count(self):
        try:
            query='select category,count(*) from books group by category'
            self.cursor.execute(query)
            counts=self.cursor.fetchall()
            for count in counts:
                print(count)
        except Exception as e:
            print(e)
        
    def second_highest(self):
        try:
            self.cursor.execute('select max(price) from books where price < (select max(price) from books)')
            data = self.cursor.fetchone()
            if data[0] is None:
                print("no second high price")
            else:
                print("second highest is", data[0])
        except Exception as e:
            print(e)
    
    def close(self):
        self.cursor.close()
        self.connect.close()
        print("connection closed")
        
        
obj = BookManagement()
try:
    while True:
        print("\n1.Insert  2.Display  3.Search  4.Update price  5.Delete")
        print("6.Below 500  7.Count by category  8.Second highest price  9.Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            obj.insert_book()
        elif choice == "2":
            obj.get_books()
        elif choice == "3":
            obj.search_book()
        elif choice == "4":
            obj.update_price()
        elif choice == "5":
            obj.delete()
        elif choice == "6":
            obj.books_below_500()
        elif choice == "7":
            obj.count()
        elif choice == "8":
            obj.second_highest()
        elif choice == "9":
            break
        else:
            print("Invalid choice")
finally:
    obj.close()