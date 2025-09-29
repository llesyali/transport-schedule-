class Company:
    def __init__(self, company_id, company_name, contact):
        self.company_id = company_id
        self.company_name = company_name
        self.contact = contact

    def show_info(self):
        print(f" Компанія: {self.company_name}, контакти: {self.contact};")
