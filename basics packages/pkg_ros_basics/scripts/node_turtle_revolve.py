#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import time



def pose_callback(msg):
    if msg.theta < 0:
        dist = 1.6 * (6.28 + msg.theta)
    else:
        dist = 1.6 * msg.theta
    
    print(dist) # maxdist = 10.04551056
   
    print('Moving in circle:')


def main():
    rospy.init_node('turtle_revolve', anonymous=True)
    velocity_publisher = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rospy.Subscriber("/turtle1/pose", Pose, pose_callback)

    vel_msg = Twist()

    rate = rospy.Rate(10)
    
    end = time.time() + 12      
    while not rospy.is_shutdown():
        vel_msg.linear.x = 0.8
        vel_msg.linear.y = 0.0
        vel_msg.linear.z = 0.0

        vel_msg.angular.x = 0.0
        vel_msg.angular.y = 0.0
        vel_msg.angular.z = 0.5

        velocity_publisher.publish(vel_msg)

        if time.time() > end:
            print('Revolution Done')
            break

        rate.sleep()

    


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
