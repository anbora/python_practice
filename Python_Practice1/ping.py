from subprocess import Popen


IPS=['10.254.243.83','10.254.243.82']

def commands(cmd):
    command = Popen(cmd, shell=True, stdout=PIPE)
    command_strip = command.stdout.read().strip()
    print command_strip

def main():
    for ip in IPS:
        ping = 'ping -c 3 %s'%ip
        commands(ping)

if __name__ == "__main__":
    main()