#include <atomic>
#include <condition_variable>
#include <mutex>
#include <queue>

template<typename T>
class MessageQueue {
    public:
    MessageQueue (unsigned long maxSize):_max_size(maxSize) {}
    
    void push(T msg) {
        {
            std::unique_lock<std::mutex> lock(_mutex);
            if(_size == _max_size) return;
            _queue.push(msg);
        }
        _cv.notify_one();
    }
    
    void pop(T& msg) {
        {
            std::unique_lock<std::mutex> lock(_mutex);
            _cv.wait(_mutex, [&]{return _size < _max_size;});
            _queue.pop();
        }
    }
    
    private:
    unsigned long _max_size;
    unsigned long _size;
    std::queue<T> _queue;
    std::condition_variable _cv;
    std::mutex _mutex;
};