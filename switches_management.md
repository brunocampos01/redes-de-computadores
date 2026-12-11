# Switch Management

Comandos de Cisco IOS, exceto onde indicado **(Huawei VRP)**. Valores entre `< >` são placeholders: troque pelos dados da sua rede.

# Basic Commands
### Check Configuration
```
show running-config
```

### Configuration Mode
- Qualquer alteração no switch deve estar no modo `config`
```
configure terminal
```
<img src="images/config.png">


### Start Switch
```
Would you like to enter the initial configuration dialog? [yes/no]:n

Continue with configuration dialog? [yes/no]: n
```


### Show interfaces each Port
```
show ip interface brief
```

<img src="images/show-interfaces.png">



### Show Status
```
show interfaces status
```

<img src="images/show-interface-s.png">


### Access Port
```
interface fastethernet 0/1
```

ou um range de portas

```
interface range fastethernet 0/1 - 24
```


### Save Changes
```
copy running-config startup-config
```

ou

```
wr
```


## Configuração de VLAN e IP, gateway
```
enable
config terminal

vlan <VLAN_ID>
name <VLAN_NAME>
exit
int vlan <VLAN_ID>
ip address <IP> 255.255.255.0
no shut
exit
ip default-gateway <GATEWAY_IP>
exit
```

###  Ping the Gateway to Test
```
ping <GATEWAY_IP>
```


## Update Switch

- Colocar o servidor TFTP no ar para fazer o download do arquivo

```
enable
config terminal

archive download-sw /overwrite /reload tftp://<TFTP_SERVER_IP>/c2960-lanbasek9-tar.150-2.SE8.tar

wr
reload
```


## Authentication (Huawei VRP)
```
system-view

aaa
authentication-scheme default
quit

authorization-scheme default
quit

accounting-scheme default
quit

local-user <USER> password irreversible-cipher <PASSWORD>
local-user <USER> privilege level 15
local-user <USER> service-type ssh http
quit
```

## Set Name
```
enable
config terminal

hostname <NAME>
```


## IP
```
enable
config terminal

ip domain-name <DOMAIN>
ip name-server <DNS_SERVER_1>
ip name-server <DNS_SERVER_2>
```


## SSH
```
enable
config terminal

crypto key generate rsa
ip ssh version 2
ip ssh authentication-retries 3
ip ssh time-out 120
line vty 0 15
transport input ssh
exit
```


## SNMP
```
enable
config terminal

snmp-server community <COMMUNITY> RO
snmp-server location <LOCATION>
snmp-server contact <EMAIL>
snmp-server chassis-id <ID>
```


## NTP
```
enable
config terminal

ntp server <NTP_SERVER_IP>
clock timezone GMT -3
```


## DNS (Huawei VRP)
```
system-view
dns resolve
dns server <DNS_SERVER_1>
dns server <DNS_SERVER_2>
dns domain <DOMAIN>
```

## Trunk Mode (Gigabit ports)
```
enable
config terminal

int range gigabitEthernet 0/1-2
switchport mode trunk
no shut
exit
```


## Create VLAN
```
enable
config terminal

vlan <VLAN_ID>
name <VLAN_NAME>
exit
int range fastEthernet 0/1 - 24
switchport mode access
switchport access vlan <VLAN_ID>
switchport port-security maximum 30
switchport port-security
spanning-tree portfast
exit
exit
```


## Configure Management IP (VLAN 1)

- Será preciso saber:
    - O switch
    - As portas
    - O backbone (Layer 3)
    - Qual a posição dele na cascata

- Acesse o backbone e crie lá a VLAN (serve para que ele permita o tráfego).
- Acesse os outros switches da cascata acima dele e também crie a VLAN.

```
enable
config terminal

int vlan 1
ip address <IP> 255.255.255.128
no shut
exit
ip default-gateway <GATEWAY_IP>
exit
```


## Remove VLAN
```
enable
config terminal

no vlan <VLAN_ID>
```

ou

```
enable
config terminal

vlan <VLAN_ID>
shutdown
```

<img src="images/vlan.png">


## VLAN trunking Port
Config type :
- Access
- Trunk

Numa porta acesso trafegam somente pacotes referentes a VLAN da porta. Então, a ligação entre 2 switches será da seguinte forma:

<img src="images/com-normal.png">

<br/>

Numa trunk port trafegam pacotes de todas as VLANs dos switches.
<br/>
A ligação entre 2 switches em modo trunk:

<img src="images/vlan-trunk.png">


## Check Configuration
- Testar via SSH pelo IP do switch e ver se a senha está funcionando. Caso esteja, salvar:
```
wr
```


## Check Neighbor Switches
```
show cdp neighbors
```

## Find 

#### MAC
- Por ser layer 2 o MAC pode ser obtido pelo switch.
- Saber todos os MAC que estão no switch
```
show mac address-table | i Fa
```

<img src="images/mac.png">

#### IP
- Para isso será necessário estar no layer 3.
- Então acessar o backbone do local.
- No comando será necessário informar o MAC do IP que queremos saber:
```
show arp | i <MAC_ADDRESS>
```


### Set Multiple MACs per Port
```
interface FastEthernet0/<PORT>
switchport port-security maximum 5
```

<img src="images/mac-port.png">


---

# Activate interface (open port)
- Se STATUS=disabled está **bloqueada**
- Se STATUS=notconnect está **desbloqueada e sem nada conectado**

```
show interfaces status
```
<img src="images/show-interfaces.png">


- Activate Interface

```
enable
config terminal

interface range fastethernet 0/1 - <X>
no shutdown
```
<img src="images/interface-range.png">

