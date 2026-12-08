#include <string>
#include <variant>

struct cm_read{

};

struct cm_add{
    int _amount;

    cm_add(int amount):_amount(amount){};
};

struct cm_sub{
    int _amount;

    cm_sub(int amount):_amount(amount){};
};


using cm = std::variant<cm_read, cm_add, cm_sub>;