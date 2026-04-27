#needed imports#
import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog


class ContactBookGUI:
    def __init__(self, root, file_path=None):
        self.root = root
        self.root.title("Contact Book GUI")
        self.root.geometry("600x400")

        self.contacts = []
        self.file_path = file_path or "contacts.json"

        self.create_widgets()
        self.load_contacts(self.file_path)

    # -----------------------------
    # UI SETUP for it to work as intended
    # -----------------------------
    def create_widgets(self):
        menu_bar = tk.Menu(self.root)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Open File", command=self.open_file)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu_bar.add_cascade(label="File", menu=file_menu)

        action_menu = tk.Menu(menu_bar, tearoff=0)
        action_menu.add_command(label="Add Contact", command=self.add_contact)
        action_menu.add_command(label="Edit Contact", command=self.edit_contact)
        action_menu.add_command(label="Delete Contact", command=self.delete_contact)
        action_menu.add_command(label="Search Contact", command=self.search_contact)
        action_menu.add_command(label="View Contacts", command=self.refresh_listbox)
        menu_bar.add_cascade(label="Actions", menu=action_menu)

        self.root.config(menu=menu_bar)

        self.listbox = tk.Listbox(self.root, width=80)
        self.listbox.pack(pady=10, fill=tk.BOTH, expand=True)

    # -----------------------------
    # FILE HANDLING as well as a way to handle it not seeing the file so it doesnt crash
    # -----------------------------
    def load_contacts(self, path):
        self.file_path = path

        if not os.path.exists(path):
            self.contacts = []
            return

        try:
            with open(path, "r") as file:
                self.contacts = json.load(file)
        except Exception:
            self.contacts = []

        self.refresh_listbox()

    def save_contacts(self):
        try:
            with open(self.file_path, "w") as file:
                json.dump(self.contacts, file, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {e}")

    def open_file(self):
        path = filedialog.askopenfilename(
            title="Open Contact File",
            filetypes=[("JSON Files", "*.json")]
        )
        if path:
            self.load_contacts(path)

    # -----------------------------
    # VALIDATION This is simply to help make sure the name is valid and return to the start if you put in a false number or letter
    # -----------------------------
    def is_valid_name(self, name):
        return name.replace(" ", "").isalpha()

    def is_valid_phone(self, phone):
        return phone.isdigit()

    # -----------------------------
    # CONTACT OPERATIONS This is where the add search delete and edit function are stored in the code
    # -----------------------------
    def add_contact(self):
        name = simpledialog.askstring("Input", "Enter name:")
        if not name or not self.is_valid_name(name):
            messagebox.showerror("Error", "Name must contain only letters.")
            return

        phone = simpledialog.askstring("Input", "Enter phone:")
        if not phone or not self.is_valid_phone(phone):
            messagebox.showerror("Error", "Phone must contain only digits.")
            return

        address = simpledialog.askstring("Input", "Enter address:")
        email = simpledialog.askstring("Input", "Enter email:")

        contact = {
            "name": name,
            "phone": phone,
            "address": address,
            "email": email
        }

        self.contacts.append(contact)
        self.save_contacts()
        self.refresh_listbox()

    def edit_contact(self):
        """Edit an existing contact by name"""
        name = simpledialog.askstring("Edit", "Enter name of contact to edit:")

        if not name:
            return

        for contact in self.contacts:
            if contact["name"].lower() == name.lower():
                # Ask for new values (pre-filled)
                new_name = simpledialog.askstring("Edit", "Enter new name:", initialvalue=contact["name"])
                if not new_name or not self.is_valid_name(new_name):
                    messagebox.showerror("Error", "Invalid name.")
                    return

                new_phone = simpledialog.askstring("Edit", "Enter new phone:", initialvalue=contact["phone"])
                if not new_phone or not self.is_valid_phone(new_phone):
                    messagebox.showerror("Error", "Invalid phone.")
                    return

                new_address = simpledialog.askstring("Edit", "Enter new address:", initialvalue=contact["address"])
                new_email = simpledialog.askstring("Edit", "Enter new email:", initialvalue=contact["email"])

                # Update contact
                contact["name"] = new_name
                contact["phone"] = new_phone
                contact["address"] = new_address
                contact["email"] = new_email

                self.save_contacts()
                self.refresh_listbox()

                messagebox.showinfo("Success", "Contact updated.")
                return

        messagebox.showwarning("Not Found", "Contact not found.")

    def delete_contact(self):
        name = simpledialog.askstring("Delete", "Enter name to delete:")

        if not name:
            return

        for contact in self.contacts:
            if contact["name"].lower() == name.lower():
                self.contacts.remove(contact)
                self.save_contacts()
                self.refresh_listbox()
                messagebox.showinfo("Success", "Contact deleted.")
                return

        messagebox.showwarning("Not Found", "Contact not found.")

    def search_contact(self):
        name = simpledialog.askstring("Search", "Enter name:")

        if not name:
            return

        for contact in self.contacts:
            if contact["name"].lower() == name.lower():
                messagebox.showinfo(
                    "Found",
                    f"Name: {contact['name']}\n"
                    f"Phone: {contact['phone']}\n"
                    f"Address: {contact['address']}\n"
                    f"Email: {contact['email']}"
                )
                return

        messagebox.showinfo("Not Found", "Contact not found.")

    # -----------------------------
    # UI UPDATE this simply updates it to strore the new contact
    # -----------------------------
    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)

        for contact in self.contacts:
            display = f"{contact['name']} | {contact['phone']} | {contact['email']}"
            self.listbox.insert(tk.END, display)


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    import sys

    file_arg = sys.argv[1] if len(sys.argv) > 1 else None

    root = tk.Tk()
    app = ContactBookGUI(root, file_arg)
    root.mainloop()