from tkinter import *
from tkinter import messagebox
from inventory import GroceryManager

class GroceryApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Grocery Management System")
        self.window.geometry("900x750")
        
        self.managerObject = GroceryManager()
        self.isDarkMode = False

        self.topPanel = Frame(window, padx=15, pady=15)
        self.topPanel.pack(fill="x", padx=15, pady=10)

        self.labelName = Label(self.topPanel, text="Item Name:", font=("Arial", 10, "bold"))
        self.labelName.pack(anchor="w")
        self.entryName = Entry(self.topPanel, font=("Arial", 11))
        self.entryName.pack(fill="x", pady=5)

        self.labelQuantity = Label(self.topPanel, text="Quantity:", font=("Arial", 10, "bold"))
        self.labelQuantity.pack(anchor="w")
        self.entryQuantity = Entry(self.topPanel, font=("Arial", 11))
        self.entryQuantity.pack(fill="x", pady=5)

        self.labelPrice = Label(self.topPanel, text="Price:", font=("Arial", 10, "bold"))
        self.labelPrice.pack(anchor="w")
        self.entryPrice = Entry(self.topPanel, font=("Arial", 11))
        self.entryPrice.pack(fill="x", pady=5)


        self.middlePanel = Frame(window, padx=15, pady=5)
        self.middlePanel.pack(fill="x", padx=15)


        self.buttonFrame1 = Frame(self.middlePanel)
        self.buttonFrame1.pack(fill="x", pady=5)

        self.buttonAdd = Button(self.buttonFrame1, text="Add Item", bg="#2E7D32", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.addItemAction)
        self.buttonAdd.pack(side="left", fill="x", expand=True, padx=4)

        self.buttonDelete = Button(self.buttonFrame1, text="Delete Item", bg="#C62828", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.deleteItemAction)
        self.buttonDelete.pack(side="left", fill="x", expand=True, padx=4)

        self.buttonUpdate = Button(self.buttonFrame1, text="Update Item", bg="#1565C0", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.updateItemAction)
        self.buttonUpdate.pack(side="left", fill="x", expand=True, padx=4)

        self.buttonShow = Button(self.buttonFrame1, text="Show Items", bg="#EF5800", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.showItemsAction)
        self.buttonShow.pack(side="left", fill="x", expand=True, padx=4)


        self.searchFrame = Frame(self.middlePanel)
        self.searchFrame.pack(fill="x", pady=10)

        self.labelSearch = Label(self.searchFrame, text="Search:", font=("Arial", 10, "bold"))
        self.labelSearch.pack(side="left", padx=5)
        
        self.entrySearch = Entry(self.searchFrame, font=("Arial", 11))
        self.entrySearch.pack(side="left", padx=5, fill="x", expand=True)

        self.buttonSearch = Button(self.searchFrame, text="Search", bg="#F57F17", font=("Arial", 10, "bold"), fg="white", width=12, height=1, bd=0, command=self.searchItemAction)
        self.buttonSearch.pack(side="left", padx=5)


        self.buttonFrame2 = Frame(self.middlePanel)
        self.buttonFrame2.pack(fill="x", pady=5)

        self.buttonSave = Button(self.buttonFrame2, text="Save", bg="#689F38", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.saveDataAction)
        self.buttonSave.pack(side="left", fill="x", expand=True, padx=4)

        self.buttonLoad = Button(self.buttonFrame2, text="Load", bg="#283593", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.loadDataAction)
        self.buttonLoad.pack(side="left", fill="x", expand=True, padx=4)

        self.buttonSort = Button(self.buttonFrame2, text="Sort Price", bg="#00838F", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.sortPriceAction)
        self.buttonSort.pack(side="left", fill="x", expand=True, padx=4)

        self.buttonToggleMode = Button(self.buttonFrame2, text="Toggle Mode", bg="#757575", fg="white", font=("Arial", 10, "bold"), height=2, bd=0, command=self.toggleModeAction)
        self.buttonToggleMode.pack(side="left", fill="x", expand=True, padx=4)


        self.bottomPanel = Frame(window, padx=15, pady=15)
        self.bottomPanel.pack(fill="both", expand=True, padx=15, pady=15)


        self.listHeader = Label(
            self.bottomPanel, 
            text="Name                                                      | Quantity                                                 | Price", 
            font=("Courier", 11, "bold")
        )
        self.listHeader.pack(anchor="w", pady=5)

        self.listBoxDisplay = Listbox(self.bottomPanel, font=("Courier", 11), bd=0, highlightthickness=0)
        self.listBoxDisplay.pack(fill="both", expand=True)

        self.applyColorTheme()

    def toggleModeAction(self):
        self.isDarkMode = not self.isDarkMode
        self.applyColorTheme()

    def applyColorTheme(self):
        if self.isDarkMode == True:
            bgCol = "#212121"
            panelCol = "#2D2D2D"
            textCol = "#FFFFFF"
            entryBg = "#424242"
            cursorCol = "white"
        else:
            bgCol = "#F5F5F5"
            panelCol = "#E0E0E0"
            textCol = "#000000"
            entryBg = "#FFFFFF"
            cursorCol = "black"

        self.window.config(bg=bgCol)
        self.topPanel.config(bg=panelCol)
        self.middlePanel.config(bg=bgCol)
        self.buttonFrame1.config(bg=bgCol)
        self.searchFrame.config(bg=bgCol)
        self.buttonFrame2.config(bg=bgCol)
        self.bottomPanel.config(bg=panelCol)

        self.labelName.config(bg=panelCol, fg=textCol)
        self.labelQuantity.config(bg=panelCol, fg=textCol)
        self.labelPrice.config(bg=panelCol, fg=textCol)
        self.labelSearch.config(bg=bgCol, fg=textCol)
        self.listHeader.config(bg=panelCol, fg=textCol)

        for entry in [self.entryName, self.entryQuantity, self.entryPrice, self.entrySearch]:
            entry.config(bg=entryBg, fg=textCol, insertbackground=cursorCol)

        self.listBoxDisplay.config(bg=entryBg, fg=textCol)

    def validateUserInputs(self):
        nameInput = self.entryName.get().strip()
        quantityInput = self.entryQuantity.get().strip()
        priceInput = self.entryPrice.get().strip()

        if nameInput == "" or quantityInput == "" or priceInput == "":
            messagebox.showerror("Error", "All fields must be filled!")
            return None

        try:
            cleanQuantity = int(quantityInput)
            if cleanQuantity < 0: return None
        except:
            messagebox.showerror("Error", "Quantity must be a valid integer number!")
            return None

        try:
            cleanPrice = float(priceInput)
            if cleanPrice < 0: return None
        except:
            messagebox.showerror("Error", "Price must be a valid decimal number!")
            return None

        return nameInput, cleanQuantity, cleanPrice

    def clearAllEntries(self):
        self.entryName.delete(0, END)
        self.entryQuantity.delete(0, END)
        self.entryPrice.delete(0, END)

    def updateListBox(self, productsList):
        self.listBoxDisplay.delete(0, END)
        for item in productsList:

            displayString = f"{item.productName:<56} | {item.productQuantity:<56} | {item.productPrice:<10}"
            self.listBoxDisplay.insert(END, displayString)

    def addItemAction(self):
        validatedData = self.validateUserInputs()
        if validatedData is not None:
            name, quantity, price = validatedData
            resultMessage = self.managerObject.addItem(name, quantity, price)
            messagebox.showinfo("Success", resultMessage)
            self.clearAllEntries()
            self.showItemsAction()

    def deleteItemAction(self):
        name = self.entryName.get().strip()
        if name == "":
            messagebox.showwarning("Warning", "Please enter the item name to delete!")
            return
        
        isDeleted = self.managerObject.deleteItem(name)
        if isDeleted == True:
            messagebox.showinfo("Success", "Product deleted successfully.")
            self.clearAllEntries()
            self.showItemsAction()
        else:
            messagebox.showerror("Error", "Product not found!")

    def updateItemAction(self):
        validatedData = self.validateUserInputs()
        if validatedData is not None:
            name, quantity, price = validatedData
            isUpdated = self.managerObject.updateItem(name, quantity, price)
            if isUpdated == True:
                messagebox.showinfo("Success", "Product updated successfully.")
                self.clearAllEntries()
                self.showItemsAction()
            else:
                messagebox.showerror("Error", "Product not found to update!")

    def showItemsAction(self):
        allProducts = self.managerObject.getAllItems()
        self.updateListBox(allProducts)

    def searchItemAction(self):
        searchKeyword = self.entrySearch.get().strip()
        if searchKeyword == "":
            self.showItemsAction()
            return
        foundProducts = self.managerObject.searchItem(searchKeyword)
        self.updateListBox(foundProducts)

    def sortPriceAction(self):
        userChoice = messagebox.askyesno("Sort Options", "Do you want to sort items from expensive to cheap?")
        self.managerObject.sortItemsByPrice(userChoice)
        self.showItemsAction()

    def saveDataAction(self):
        self.managerObject.saveToFile()
        messagebox.showinfo("Success", "Data saved successfully to file.")

    def loadDataAction(self):
        if self.managerObject.loadFromFile() == True:
            messagebox.showinfo("Success", "Data loaded successfully from file.")
            self.showItemsAction()
        else:
            messagebox.showerror("Error", "No saved file found!")