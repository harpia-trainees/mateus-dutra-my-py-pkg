#!/usr/bin/env python3
import rclpy #vai precisar em todos seus nodulos de python
from rclpy.node import Node
from example_interfaces.msg import String   #Para importar o tipo string que sera usado para criar um publisher/receiver 
#Observacao : Sempre que adicionar um import,adicionar um depend no arquivo package.xml

#O nodulo nao e o arquivo em si, e sim o que esta dentro dele

class RobotNewsStationNode(Node):

    def __init__(self):
        super().__init__("robot_news_station")
        self.nomerobo =  "vasco da gama"
        self.publisher_ = self.create_publisher(String,"robot_news",10)        ## Comando para criar publisher(Tipo de dado,Nome,Q_size)
        self.timer_  = self.create_timer(0.5 , self.publish_news)          ##Cria  um timer(tempo para publicar , funcao para chamar )
        self.get_logger().info("Minha estacao de noticias de robo começou")



    def publish_news(self):
        msg = String()
        msg.data = "Ola, esse é o robo " + self.nomerobo
        self.publisher_.publish(msg)


     
 
def main(args=None):
    rclpy.init(args=args)#tem que ter
    node = RobotNewsStationNode()
    rclpy.spin(node) #keep the node alive,until cntrl+c
    rclpy.shutdown()#tem que ter




if __name__ == "__main__":
    main()  
