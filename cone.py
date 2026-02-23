import configparser

config = configparser.ConfigParser()
config.read("config.ini")

print(config["book_details"]["science"])
 

student_details = {
    1: ["math", "history"],
    2: ["biology", "chemistry"],
    3: ["science"]
}
