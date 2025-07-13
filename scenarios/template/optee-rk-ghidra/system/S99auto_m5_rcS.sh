#!/bin/sh
#
# Start a script from m5 readfile
#
is_m5(){
    if [ "$(devmem 0xFF170000 32)" = "0xDEADBEEF" ]; then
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
      m5 readfile | sh;
      echo "m5 bash script finished"
    else
      echo "We are not in gem5"
      #mounting user folder
      echo "mounting /dev/mmcblk0p6 on /mnt"
      mount /dev/mmcblk0p6 /mnt -o sync
      #auto launching if the first pin (GPIO2_A7) is pull to GND
      if [ "$(gpioget gpiochip2 7)" == "0" ]; then
          export AUTO_START_JUMPER=true
          taskset 0x1 sh /mnt/auto.rcS
      fi
      export AUTO_START_JUMPER=false
      #taskset 0x1 sh /mnt/auto.rcS
    fi
    ;;
  stop)
    ;;
  *)
    echo $"Usage: $0 {start|stop|restart}"
    exit 1
esac

exit $?