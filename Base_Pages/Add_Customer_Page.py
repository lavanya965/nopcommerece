import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Add_Customer_Page():

    link_customer_menu_xpath = ''
    link_customer_menuoption_xpath = ""
    link_addnew_xpath = ""
    text_email_id = ""
    text_password_id = ""
    text_fname_id = ""
    text_lname_id = ""
    rdo_gender_female_id = ""
    rdo_gender_male_id = ""
    txt_dob_id = ""
    text_companyname_id = ""
    chbx_tax_exempt_id = ""
    newsletter_cusrole_list_xpath = ""
    cusrole_guests_xpath = ""
    cusrole_adminstrators_xpath = ""
    cusrole_forummoderators_xpath = ""
    cusrole_registered_xpath = ""
    cusrole_vendors_xpath = ""
    drpdwn_mngrofvendors_id = ""
    text_admincomment_id = ""
    text_save_xpath = ""


    def __init__(self, driver):
        self.driver = driver

    def click_customers(self):
        self.driver.find_element(By.XPATH,self.link_customer_menu_xpath).click()

    def click_customers_from_menu_options(self):
        self.driver.find_element(By.XPATH,self.link_addnew_xpath).click()


    def click_addnew(self):
        self.driver.find_element(By.XPATH,self.link_addnew_xpath).click()

    def enter_email(self, email):
        self.driver.find_element(By.ID,self.text_email_id).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(By.ID,self.text_password_id).send_keys(password)

    def enter_fname(self, fname):
        self.driver.find_element(By.ID,self.text_fname_id).send_keys(fname)

    def enter_lname(self, lname):
        self.driver.find_element(By.ID,self.text_lname_id).send_keys(lname)

    def select_gender(self,gender):
        if gender == 'Female':
            self.driver.find_element(By.ID,self.rdo_gender_female_id).click()
        elif gender == 'Male':
            self.driver.find_element(By.ID,self.rdo_gender_male_id).click()
        else:
            self.driver.find_element(By.ID,self.rdo_gender_female_id).click()

    def enter_dob(self,dob):
        self.driver.find_element(By.ID,self.txt_dob_id).send_keys(dob)

    def enter_companyname(self,companyname):
        self.driver.find_element(By.ID,self.text_companyname_id).send_keys(companyname)

    def select_txt_exempt(self):
        self.driver.find_element(By.ID,self.chbx_tax_exempt_id).click()
        time.sleep(5)
    def select_newsletter(self,value):
        elements = self.driver.find_element(By.XPATH,self.newsletter_cusrole_list_xpath)
        newsletter_field = elements[0]
        newsletter_field.click()
        time.sleep(5)
        if value == 'Your store name':
            self.driver.find_element(By.XPATH,"//li[contains(text(), 'Your store name')]").click()
        elif value == 'Test store 2':
            self.driver.find_element(By.XPATH,"//li[contains(text(), 'Test store 2')]").click()

        else:
            self.driver.find_element(By.XPATH,"//li[contains(text(), 'Your store name')]").click()



    def select_customer_role(self,role):
        elements = self.driver.find_element(By.XPATH,self.newsletter_cusrole_list_xpath)
        cusrole_field = elements[1]
        cusrole_field.click()
        time.sleep(5)
        if role == 'Guest':
            self.driver.find_element(By.XPATH,self.cusrole_registered_xpath).click()
            time.sleep(5)
            cusrole_field.click()
            self.driver.find_element(By.XPATH,self.cusrole_guests_xpath).click()
        elif role == 'Administrators':
            self.driver.find_element(By.XPATH,self.cusrole_adminstrators_xpath).click()
        elif role == 'Forum Moderators':
            self.driver.find_element(By.XPATH,self.cusrole_forummoderators_xpath).click()

        elif role == "Registered":
            pass
        elif role == "Vendors":
            self.driver.find_element(By.XPATH,self.cusrole_vendors_xpath).click()

        else:
            self.driver.find_element(By.XPATH,self.cusrole_adminstrators_xpath).click()


    def select_manager_vendar(self,value):
        drp_dwn = Select(self.driver.find_element(By.XPATH,self.drpdwn_mngrofvendors_id))
        drp_dwn.select_by_value(value)

    def enter_admin_comments(self,admincomments):
        self.driver.find_element(By.XPATH,self.text_admincomment_id).send_keys(admincomments)

    def click_save(self):
        self.driver.find_element(By.XPATH,self.text_save_xpath).click()
