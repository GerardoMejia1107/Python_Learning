from system import load_log


ips_dictionary = {}

def main():
    log_lines = load_log("/home/punk_vinsmoke/Desktop/Python_Learning/Collections/ex1/her.txt")
    for ip in log_lines:
        if(ip in ips_dictionary):
            ips_dictionary[ip] +=1
        else:
            ips_dictionary[ip] = 1
    
    max_ip = max(ips_dictionary, key=ips_dictionary.get)
    print(ips_dictionary.get)
    print(f"The most frequent ip is {max_ip} - with: {ips_dictionary[max_ip]} times")



main()
