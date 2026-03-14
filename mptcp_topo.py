from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import OVSKernelSwitch
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.node import RemoteController

class MPTCPTopo(Topo):
    def build(self):
        ### Set Host
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        ### set Switch
        # gateway switch
        s_left = self.addSwitch('s1')
        s_right = self.addSwitch('s2')

        # top path
        s_t1 = self.addSwitch('s3')
        s_t2 = self.addSwitch('s4')
        s_t3 = self.addSwitch('s5')

        # mid path
        s_m1 = self.addSwitch('s6')

        # bottom path
        s_b1 = self.addSwitch('s7')
        s_b2 = self.addSwitch('s8')


        ### set link
        self.addLink(h1, s_left, bw=9)
        self.addLink(h2, s_right, bw=9)

        self.addLink(s_left, s_t1, bw=2)
        self.addLink(s_t1, s_t2, bw=2)
        self.addLink(s_t2, s_t3, bw=2)
        self.addLink(s_t3, s_right, bw=2)

        self.addLink(s_left, s_m1, bw=1)
        self.addLink(s_m1, s_right, bw=1)

        self.addLink(s_left, s_b1, bw=6)
        self.addLink(s_b1, s_b2, bw=6)
        self.addLink(s_b2, s_right, bw=6)

def run():
    setLogLevel('info')

    topo =  MPTCPTopo()

    net = Mininet(topo=topo, link=TCLink, switch=OVSKernelSwitch, controller=RemoteController)

    net.start()

    print("\nTopo has been built, please enter mininet instructions")
    CLI(net)

    net.stop()

if __name__ == '__main__':
    run()