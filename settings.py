import os

tftpserver = '10.24.35.253'

sideframecolour = 'gray15'
bottomframecolour = 'gray15'
topframeacolour = 'gray20'
topframebcolour = 'gray20'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dbfile = os.path.join(BASE_DIR, "netAdmin.db")
directorypathroot = BASE_DIR + "/"
devicegroups = os.path.join(BASE_DIR, "devicegroups")
pythonicon = os.path.join(BASE_DIR, "netdevnode2.png")
devicesaveddata = os.path.join(BASE_DIR, "devicedata") + "/"
tftprootdir = os.path.join(BASE_DIR, "devicedata", "tftp_temp")

directorylocation = os.path.join(BASE_DIR, "devicedata", "tftp_temp") + "/"
filesource = os.path.join(BASE_DIR, "devicedata", "tftp_temp") + "/"
filedestination = os.path.join(BASE_DIR, "devicedata") + "/"
changetoDEVICEDATAdirectory = BASE_DIR

listOfCMDs = ['show version',
              'show running-config',
              'show ip interface brief',
              'show ip route',
              'show interface gigabitEthernet 0/0',
              'show interface gigabitEthernet 0/1',
              'show interface gigabitEthernet 0/2',
              'show interface gigabitEthernet 0/3',
              'show interface gigabitEthernet 0/4',
              'show interface gigabitEthernet 1/0',
              'show interface gigabitEthernet 1/1',
              'show arp',
              'show flash:',
              'show vlan']

print("(settings.py) = page test")