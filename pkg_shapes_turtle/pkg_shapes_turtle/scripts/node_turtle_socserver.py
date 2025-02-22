#!/usr/bin/env python
import rospy
import math
import time

from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty

import socket


class MoveTurtle:

    def __init__(self):

        self._curr_x = 0
        self._curr_y = 0
        self._curr_theta = 0
        self._curr_deg = 0

        self._config_ros_pub_topic = '/turtle1/cmd_vel'
        self._config_ros_sub_topic = '/turtle1/pose'

        self._server = socket.socket()
        self._clientsocket = None
        self._clientaddr = None


    def func_ros_sub_callback(self, pose_message):
        self._curr_x = pose_message.x
        self._curr_y = pose_message.y
        self._curr_theta = pose_message.theta
        if self._curr_theta < 0:
            self._curr_deg = 360 - abs(math.degrees(self._curr_theta))
        else:
            self._curr_deg = abs(math.degrees(self._curr_theta))


    def soc_serverInit(self, ip='localhost', port=9999, conn=1):
        self._server.bind((ip, 9999))
        rospy.loginfo("Server started")
        rospy.loginfo("IP-{}".format(ip) + " Port-{}".format(port))
        self._server.listen(conn)


    def clientConnect(self):
        rospy.loginfo("Waiting for Client connection....")
        while True:
            self._clientsocket, self._clientaddr = self._server.accept()
            rospy.loginfo("Connected: {}".format(self._clientaddr))
            self._clientsocket.send("Hello from the Server!")
            rospy.loginfo(self._clientsocket.recv(1024).decode())
            break


    def back_clr(self):
        rospy.wait_for_service('reset')
        clear_bg = rospy.ServiceProxy('reset', Empty)
        clear_bg()
        rospy.sleep(1)


    def execCommand(self):
        try:
            command = int(self._clientsocket.recv(1024).decode())
            self.back_clr()
            rospy.sleep(1)
            self.ShapeMove(command)
            self._clientsocket.send("OK")
            return True
        except:
            self._clientsocket.send("ERROR")
            rospy.sleep(1)
            self._clientsocket.close()
            return False


    def func_move_straight(self, param_dis, param_speed, param_dir):
        obj_velocity_mssg = Twist()
        obj_pose_mssg = Pose()

        start_x = self._curr_x
        start_y = self._curr_y

        handle_pub_vel = rospy.Publisher(
            self._config_ros_pub_topic, Twist, queue_size=10)

        var_loop_rate = rospy.Rate(10)

        if(param_dir == 'b'):
            obj_velocity_mssg.linear.x = (-1) * abs(int(param_speed))
        else:
            obj_velocity_mssg.linear.x = abs(int(param_speed))

        dis_moved = 0.0

        while not rospy.is_shutdown():

            if ((dis_moved < param_dis)):
                handle_pub_vel.publish(obj_velocity_mssg)

                var_loop_rate.sleep()

                dis_moved = abs(
                    math.sqrt(((self._curr_x - start_x) ** 2)
                               + ((self._curr_y - start_y) ** 2)))
                #print('Distance Moved: {}'.format(dis_moved))
            else:
                break

        obj_velocity_mssg.linear.x = 0
        handle_pub_vel.publish(obj_velocity_mssg)
        #print('Destination Reached')


    def func_rotate(self, param_degree, param_speed, param_dir):
        obj_velocity_mssg = Twist()
        #Sobj_pose_mssg = Pose()

        start_degree = self._curr_deg
        current_degree = self._curr_deg

        handle_pub_vel = rospy.Publisher(
            self._config_ros_pub_topic, Twist, queue_size=10)

        var_loop_rate = rospy.Rate(10)

        if(param_dir == 'a'):
            obj_velocity_mssg.angular.z = math.radians(
                abs(int(param_speed)))
        else:
            obj_velocity_mssg.angular.z = (-1) * \
                math.radians(abs(int(param_speed)))

        degree_rotated = 0.0

        while not rospy.is_shutdown():
            if((round(degree_rotated) < param_degree)):
                handle_pub_vel.publish(obj_velocity_mssg)

                var_loop_rate.sleep()

                current_degree = self._curr_deg

                degree_rotated = abs(current_degree - start_degree)
                #print('Degree Rotated: {}'.format(degree_rotated))
            else:
                break

        obj_velocity_mssg.angular.z = 0
        handle_pub_vel.publish(obj_velocity_mssg)
        #print('Angle Reached')


    def movCircle(self):
        obj_velocity_mssg = Twist()
        obj_pose_mssg = Pose()

        start_degree = self._curr_deg
        current_degree = self._curr_deg

        handle_pub_vel = rospy.Publisher(
            self._config_ros_pub_topic, Twist, queue_size=10)

        lin_vel = 0.8
        ang_vel = 0.5
        max_degree = 360

        obj_velocity_mssg.linear.x = lin_vel
        obj_velocity_mssg.angular.z = ang_vel

        rospy.loginfo('Circle')

        while round(current_degree) < round(max_degree):
            handle_pub_vel.publish(obj_velocity_mssg)

            current_degree = self._curr_deg - start_degree

        obj_velocity_mssg.linear.x = 0
        obj_velocity_mssg.angular.z = 0
        handle_pub_vel.publish(obj_velocity_mssg)
        rospy.loginfo('Circle Complete!')


    def ShapeMove(self, sides):
        if sides > 2:
            rospy.loginfo('Polygon of {} Sides'.format(sides))
            angle = (360/sides)

            for i in range(sides):
                #self.func_rotate(angle, '20', 'a')
                if sides < 5:
                    len = 2.5
                else:
                    len = 1.6
                self.func_move_straight(len, '2', 'f')
                rospy.sleep(0.5)
                self.func_rotate(angle, '15', 'a')

            rospy.loginfo('Polygon of {} Sides Complete!'.format(sides))

        else:
            self.movCircle()


def main():
    rospy.init_node('turtle_server', anonymous=True)
    turtle = MoveTurtle()
    handle_sub_pose = rospy.Subscriber(turtle._config_ros_sub_topic,
                                       Pose, turtle.func_ros_sub_callback)

    turtle.soc_serverInit()
    turtle.clientConnect()
    clientON = True
    while clientON:
        try:
            clientON = turtle.execCommand()
        except KeyboardInterrupt:
            turtle._clientsocket.close()
            rospy.sleep(1)
            break

    #rospy.spin()


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
