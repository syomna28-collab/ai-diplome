def clean_name(name):
    name = name.strip()
    name = " ".join(name.split())
    words = name.split()
    new_name = []
    for word in words:
        word = word[0].upper() + word[1:].lower()
        new_name = new_name + [word]

    name = " ".join(new_name)
    return name
def clean_phone(phone):
    phone = phone.strip()
    phone = phone.replace(" ", "")
    phone = phone.replace("+20", "0")
    return phone
def clean_email(email):
    email = email.strip()
    email = email.replace(" ", "")
    return email
def validate_phone(phone):
    reasons = ""
    if len(phone)!=11:
        reasons += "Invalid phone number length,"
    if not phone.isdigit():
        reasons += "Phone number contains non digit characters,"
    if not phone.startswith(("010", "011", "012", "015")):
        reasons += "Invalid phone number prefix,"
    return reasons
def validate_email(email):
    reasons = ""
    if email.count("@") != 1:
        reasons += "Invalid email address, "
    if not email.endswith((".com", ".eg")):
        reasons += "Invalid email end , "
    return reasons
def process_contacts():
    total = 0
    valid = 0
    rejected = 0
    with open("contacts_raw.txt", "r", encoding="utf-8") as file, \
         open("contacts_clean.txt", "w", encoding="utf-8") as clean_file, \
         open("rejected.txt", "w", encoding="utf-8") as rejected_file:
        for line in file:
            data = line.strip().split(";")
            if len(data) != 3:
                continue
            total += 1
            name = clean_name(data[0])
            phone = clean_phone(data[1])
            email = clean_email(data[2])
            phone_errors = validate_phone(phone)
            email_errors = validate_email(email)
            reasons = phone_errors + email_errors
            if reasons == "":
                clean_file.write(
                    f"{name};{phone};{email}\n"
                )
                valid += 1
            else:
                rejected_file.write(
                    f"{name};{phone};{email}\n"
                )
                rejected_file.write(
                    f"Reasons: {reasons}\n\n"
                )
                rejected += 1

    print(f"Total: {total} | Valid: {valid} | Rejected: {rejected}")
process_contacts()
