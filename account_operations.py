import mysql.connector as connector

class operations:

    def __init__(self):
        self.con=connector.connect( host="localhost",
                                    user="root",
                                    password="pass. that you call your sql pass",
                                    database="pythontest")
        sql='create table if not exists accounts(accountno int primary key , name varchar(50) , email varchar(50), balance int)'
        cur=self.con.cursor()
        cur.execute(sql)
        print("Account Created successfully")


    def insert_account(self,accountno,name, email, balance):
        sql="INSERT INTO accounts (accountno,name,email,balance) VALUES ({},'{}','{}',{})".format(accountno,name,email,balance)
        cur=self.con.cursor()
        cur.execute(sql)
        self.con.commit()
        print("Data is save to logbook")
   

    def view_accounts(self):
        sql='SELECT * FROM accounts'
        cur=self.con.cursor()
        cur.execute(sql)
        for row in cur:
            print("Account no :", row[0])
            print("Name       :", row[1])
            print("Email      :", row[2])
            print("Balance    :", row[3])
            print()
            print()
        
        
        
    def delete_account(self,accountno):
        sql= "delete from accounts where accountno ={} ".format(accountno)
        cur=self.con.cursor()
        cur.execute(sql)
        self.con.commit()
        print("Account has been Deleted")



    def deposit_money(self, accountno, amount):
        cur = self.con.cursor()

        if amount <= 0:
            print("Deposit amount must be greater than 0")
            return

        sql = "SELECT balance FROM accounts WHERE accountno = {}".format(accountno)
        cur.execute(sql)
        result = cur.fetchone()

        if result:
            sql = "UPDATE accounts SET balance = balance + {} WHERE accountno = {}".format(amount, accountno)
            cur.execute(sql)
            self.con.commit()
            print("Money deposited successfully")
        else:
            print("Account not found")
                
                
    def withdraw_money(self, accountno, amount):
        cur = self.con.cursor()
        sql = "SELECT balance FROM accounts WHERE accountno = {}".format(accountno)
        cur.execute(sql)
        result = cur.fetchone()

        if result:
            current_balance = result[0]

        if current_balance >= amount:
            # balance kam karo
            sql = "UPDATE accounts SET balance = balance - {} WHERE accountno = {}".format(amount, accountno)
            cur.execute(sql)
            self.con.commit()
            print("Money withdrawn successfully")
        else:
            print("Insufficient balance")
            
    
    def check_balance(self, accountno):
        cur = self.con.cursor()

    # name aur balance nikalna
        sql = "SELECT name, balance FROM accounts WHERE accountno = {}".format(accountno)
        cur.execute(sql)
        result = cur.fetchone()

        if result:
            print("Account Holder :", result[0])
            print("Total Balance  :", result[1])
        else:
            print("Account not found")
         
