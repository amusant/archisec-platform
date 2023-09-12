#!/bin/sh
#
# Start a script from m5 readfile
#
is_m5(){
    if [ "$(devmem 0xFF170000 32)" = "" ]; then
        echo true
    else
        echo false
    fi
}

case "$1" in
  start)
    echo "devmem 0xFF170000 32:" "$(devmem 0xFF170000 32)"
    echo "Launching m5 test function"
    echo "is_m5:" "$(is_m5)"
    if [ "$(is_m5)" == true ]; then
      echo "We are in gem5"
      echo "m5 bash script finished"
    else
      echo "We are not in gem5"
    fi
    ;;
  stop)
    ;;
  restart|reload)
    ;;
  *)
    echo $"Usage: $0 {start|stop|restart}"
    exit 1
esac

exit $?