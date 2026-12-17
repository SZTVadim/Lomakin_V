from pathlib import Path

# ЗАДАНИЕ 1.
log_path = (Path(__file__).resolve().parent.parent / "data_test" /
            "application.log")


def find_log_entries(error: str):
    with open(log_path, "r") as log_file:
        for line in log_file:
            if error in line:
                print(line.strip())


find_log_entries("ERROR")


# ЗАДАНИЕ 2. Генератор талонов для автосервиса
def service_tickets(total):
    for i in range(1, total + 1):
        yield f"Талон №{i}"


service_tickets_generator = service_tickets(3)

print(next(service_tickets_generator))

for ticket in service_tickets_generator:
    print(ticket)
