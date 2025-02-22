#!/usr/bin/env python

import rospy
import socket


class TurtleClient:

    def __init__(self):

        self.shapesDict = {'circle': 0, 'triangle': 3, 'square': 4,
                           'pentagon': 5, 'hexagon': 6, 'heptagon': 7,
                           'octagon': 8, 'nonagon': 9, 'decagon': 10}
        self.client = socket.socket()


    def clientInit(self, ip='localhost', port=9999):
        self.client.connect((ip, port))
        rospy.loginfo("Conntected to the Server")
        rospy.loginfo("IP-{}".format(ip) + " Port-{}".format(port))
        rospy.loginfo(self.client.recv(1024).decode())
        self.client.send("Hello from the Turtle Client!")


    def sendCommand(self):
        try:
            shape = raw_input("Enter the shape: ")
            cmd = self.shapesDict[shape]
            self.client.send(str(cmd))
            reply = self.client.recv(1024).decode()
            if reply == 'OK':
                rospy.loginfo("Successfully completed the {}".format(shape))
            else:
                rospy.loginfo("Failed to complete the {}".format(shape))
        except:
            rospy.loginfo("Invalid Shape")

def main():
    rospy.init_node('turtle_client', anonymous=True)

    tc = TurtleClient()

    tc.clientInit()
    #try:
    while not rospy.is_shutdown():
        try:
            tc.sendCommand()
        except:
            break
    #except:
    #    tc.client.close()


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
