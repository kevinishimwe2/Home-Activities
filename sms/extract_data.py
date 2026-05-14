import re

def momo_transactions(file_path):
    
    received_total = 0
    sent_total = 0
    
    # regex pattern for received transactions (received, deposit)
    received_pattern = r"(?:received|deposit of)\s+([0-9]+)\s*RWF"
    # regex pattern for sent transactions (payment, transfer, withdrawal)
    sent_pattern = r"(?:payment of|transferred to|withdrawn|transaction of)\s+([0-9,]+)\s*RWF"

    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
        
    #  Total money recieved
        received_matches = re.findall(received_pattern, content, re.IGNORECASE)
        for amount in received_matches:
            received_total += int(amount.replace(',', ''))
            
    # Total money sent/paid
        sent_matches = re.findall(sent_pattern, content, re.IGNORECASE)
        for amount in sent_matches:
            sent_total += int(amount.replace(',', ''))

    # Total sum of received and sent money
    grand_total = received_total + sent_total

    print(f"{'TYPE':<20} | {'TOTAL AMOUNT':<20}")
    print("-" * 45)
    print(f"{'Total Received':<20} | {received_total:,} RWF")
    print(f"{'Total Sent/Paid':<20} | {sent_total:,} RWF")
    print("-" * 45)
    print(f"{'TOTAL AMOUNT THAT PASSED IN THE ACCOUNT':<20} | {grand_total:,} RWF")
    print("-" * 45)
    print(f"Total received transactions: {len(received_matches)}")
    print(f"Total sent transactions: {len(sent_matches)}")
    print("_" * 45)
# Run the function with the specified file
momo_transactions('modified_sms_v2.xml')