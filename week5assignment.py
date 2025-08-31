#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
class Smartphone:
#Add attributes and methods to bring the class to life!
    def __init__(self, brand, model, storage):#Use constructors to initialize each object with unique values.
        self.brand = brand
        self.model = model
        self.storage = storage
    def display_info(self):
        print(f"Smartphone Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")
    def storage_full(self):
        if self.storage > 2:
            print(f"The storage of {self.model} is not full. You can store more files.")
        else:
            print(f"The storage of {self.model} is full. Please delete some files to free up space.")
    def take_photo(self):
        return f"Click! Taking a photo with {self.model} camera."
#Creating an object of the class
phone_1 = Smartphone("Apple", "iPhone 14", 128)
phone_2 = Smartphone("Samsung", "Galaxy S21", 256)
#Add an inheritance layer to explore polymorphism or encapsulation.
class AdvancedSmartphone(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels
    def display_advanced_info(self):
        self.display_info()
        print(f"Camera: {self.camera_megapixels}MP")
    def take_photo(self):
        return f"Say cheese! Taking a photo with {self.model} camera."
    def __init__(self):
        self.__private_attribute = "This is private"
    def get_private_attribute(self):
        print (self.__private_attribute)
#Creating an object of the subclass
phone_3 = AdvancedSmartphone("Google", "Pixel 6", 128, 50)
#Polymorphism in action
print(phone_1.take_photo()) #Output: Click! Taking a photo with iPhone 14 camera.
print(phone_3.take_photo()) #Output: Say cheese! Taking a photo with Pixel 6 camera.

phone_3.get_private_attribute()
