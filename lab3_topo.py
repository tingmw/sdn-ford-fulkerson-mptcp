from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import OVSKernelSwitch, RemoteController
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel, info

class MPTCPTopo(Topo):
    def build(self):
        # Set Host
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        # set Switch
        s1 = self.addSwitch('s1', cls=OVSKernelSwitch, failMode='standalone')

        ## set link
        # link : h1 <-> s1
        self.addLink(h1, s1, bw=10)
        self.addLink(h1, s1, bw=10)
        self.addLink(h1, s1, bw=10)

        # link : s1 <-> h2
        self.addLink(h2, s1, bw=30)

def run():
    setLogLevel('info')

    topo =  MPTCPTopo()

    net = Mininet(topo=topo, link=TCLink, switch=OVSKernelSwitch, ipBase='10.0.0.0/8', controller=None)
    net.start()

    ###  shell cmd
    h1 = net.get('h1')
    h2 = net.get('h2')
    s1 = net.get('s1')

    # flush ip
    s1.cmd('ifconfig s1-eth1 0') 
    s1.cmd('ifconfig s1-eth2 0')
    s1.cmd('ifconfig s1-eth3 0')
    s1.cmd('ifconfig s1-eth4 0')
    
    h1.cmd('ifconfig h1-eth0 0')
    h1.cmd('ifconfig h1-eth1 0')
    h1.cmd('ifconfig h1-eth2 0')
    h2.cmd('ifconfig h2-eth0 0')

    # set IP for each NIC
    h1.cmd('ifconfig h1-eth0 10.0.0.1 netmask 255.255.255.0')
    h1.cmd('ifconfig h1-eth1 10.0.0.2 netmask 255.255.255.0')
    h1.cmd('ifconfig h1-eth2 10.0.0.3 netmask 255.255.255.0')
    h2.cmd('ifconfig h2-eth0 10.0.0.4 netmask 255.255.255.0')

    h1.cmd('ifconfig h1-eth1:0 10.0.0.5 netmask 255.255.255.0')

	## [optional] optimized
    #'''
    #h1.cmd('sysctl -w net.ipv4.conf.all.arp_announce=2')
    #h1.cmd('sysctl -w net.ipv4.conf.all.arp_ignore=1')
    #h1.cmd('sysctl -w net.ipv4.conf.all.rp_filter=1')
    #h2.cmd('sysctl -w net.ipv4.conf.all.rp_filter=1')
    #'''

    # Set h1 MPTCP
    print('Configure MPTCP on h1')
    h1.cmd('ip mptcp limits set subflow 4')
    h1.cmd('ip mptcp endpoint add 10.0.0.2 dev h1-eth1 subflow')
    h1.cmd('ip mptcp endpoint add 10.0.0.3 dev h1-eth2 subflow')
    
    h1.cmd('ip mptcp endpoint add 10.0.0.5 dev h1-eth1 subflow')

    # Set h2 MPTCP
    print('Configure MPTCP on h2')
    h2.cmd('ip mptcp limits set subflow 4')
    h2.cmd('ip mptcp limits set add_addr_accepted 4')

    ## set routing policy & routing table
    # set the relationship betw src IP & table num
    h1.cmd('ip rule add from 10.0.0.1 table 1')
    h1.cmd('ip rule add from 10.0.0.2 table 2')
    h1.cmd('ip rule add from 10.0.0.3 table 3')
#####
    h1.cmd('ip rule add from 10.0.0.5 table 4')
    h1.cmd('ip route add 10.0.0.0/24 dev h1-eth1 scope link table 4')
    h1.cmd('ip route add default via 10.0.0.5 dev h1-eth1 table 4')
#####
    # set the sending rule (des IP -> ouput port)
    h1.cmd('ip route add 10.0.0.0/24 dev h1-eth0 scope link table 1')
    h1.cmd('ip route add 10.0.0.0/24 dev h1-eth1 scope link table 2')
    h1.cmd('ip route add 10.0.0.0/24 dev h1-eth2 scope link table 3')

    # set default route (if there's no match rule)
    h1.cmd('ip route add default via 10.0.0.1 dev h1-eth0 table 1')
    h1.cmd('ip route add default via 10.0.0.2 dev h1-eth1 table 2')
    h1.cmd('ip route add default via 10.0.0.3 dev h1-eth2 table 3')


    print("\nTopo has been built, please enter mininet instructions")
    CLI(net)

    net.stop()

if __name__ == '__main__':
    run()