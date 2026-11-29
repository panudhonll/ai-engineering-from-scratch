alias labls='ls -la'

lowest() {
    grep 'loss' "$1" | sort -k4,4 -n | head -n 1
}