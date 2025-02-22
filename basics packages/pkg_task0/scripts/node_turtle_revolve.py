#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

                       #________________Commit 2________________

def pose_callback(msg):
    if msg.theta < 0:                          # distance calculate in callback with theta
        dist = 1.6 * (6.28 + msg.theta)
    else:
        dist = 1.6 * msg.theta
   
    print('Moving in circle:')
    print(dist)


def main():
    rospy.init_node('turtle_revolve', anonymous=True)                                # node initiate         
    velocity_publisher = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)   # Publisher initiate
    rospy.Subscriber("/turtle1/pose", Pose, pose_callback)                           # Subscriber initiate to callback

    vel_msg = Twist()

    #rate = rospy.Rate(10)
    
    lin_vel = 0.8                              # linear velocity
    ang_vel = 0.5                              # angular velocity
    maxdist = 2 * 3.14 * lin_vel/ang_vel       # radius = lin_vel/ang_vel , maxdist = 2*pi*radius (circumference)   

    time_init = rospy.Time.now().to_sec()      # initiate time

    while current_dist < maxdist:              # update twist till circle complete
        vel_msg.linear.x = lin_vel
        vel_msg.linear.y = 0.0
        vel_msg.linear.z = 0.0

        vel_msg.angular.x = 0.0
        vel_msg.angular.y = 0.0
        vel_msg.angular.z = ang_vel

        velocity_publisher.publish(vel_msg)    # publish Twist

        time_now = rospy.Time.now.to_sec()     # time update
        current_dist = lin_vel * (time_now - time_init)            # update current distance = linear speed * time
       
    
    print('Revolution Done')



if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
