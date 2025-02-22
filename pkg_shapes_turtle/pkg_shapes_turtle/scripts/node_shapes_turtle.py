#!/usr/bin/env python
import rospy
import math
import time

from geometry_msgs.msg import Twist
from turtlesim.msg import Pose



class MoveTurtle:

    def __init__(self):

        self._curr_x = 0
        self._curr_y = 0
        self._curr_theta = 0
        self._curr_deg = 0

        #self.vel_msg = Twist()

        #self._dist = 2
        #self._vel = 10
        #self._angvel =

        self._config_ros_pub_topic = '/turtle1/cmd_vel'
        self._config_ros_sub_topic = '/turtle1/pose'


    def func_ros_sub_callback(self, pose_message):
        self._curr_x = pose_message.x
        self._curr_y = pose_message.y
        self._curr_theta = pose_message.theta
        if self._curr_theta < 0:
            self._curr_deg = 360 - abs(math.degrees(self._curr_theta))
        else:
            self._curr_deg = abs(math.degrees(self._curr_theta))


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
                    math.sqrt(((self._curr_x - start_x) ** 2) + ((self._curr_y - start_y) ** 2)))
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

        print('Circle')

        while round(current_degree) < round(max_degree):
            handle_pub_vel.publish(obj_velocity_mssg)

            current_degree = self._curr_deg - start_degree

        obj_velocity_mssg.linear.x = 0
        obj_velocity_mssg.angular.z = 0
        handle_pub_vel.publish(obj_velocity_mssg)
        print('Circle Complete!')


    def polygonMove(self, sides):
        if sides > 2:
            print('Polygon of {} Sides'.format(sides))
            angle = (360/sides)

            for i in range(sides):
                #self.func_rotate(angle, '20', 'a')
                self.func_move_straight(1.6, '2', 'f')
                rospy.sleep(0.5)
                self.func_rotate(angle, '15', 'a')

            print('Polygon of {} Sides Complete!'.format(sides))

        else:
            self.movCircle()


def main():
    rospy.init_node('shapes_turtle', anonymous=True)
    turtle = MoveTurtle()
    handle_sub_pose = rospy.Subscriber(turtle._config_ros_sub_topic, Pose, turtle.func_ros_sub_callback)

    sides = input("Enter polygon sides: ")
    turtle.polygonMove(int(sides))

    rospy.spin()


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
