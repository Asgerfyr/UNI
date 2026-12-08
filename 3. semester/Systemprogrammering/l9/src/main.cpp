#include "message.h"
#include "MessageQueue.h"
#include <iostream>


int main(int argc, char const *argv[])
{

    MessageQueue<cm> mq{3};

    


    std::cout << "hello" << std::endl;
    return 0;
}
