#include "MessageQueue.h"
#include "message.h"

class Publicher{
public:
    Publicher(MessageQueue<cm>& mq){
        _mq = mq;
    };

    void run(){

    }


private:
    MessageQueue<cm> _mq;

}