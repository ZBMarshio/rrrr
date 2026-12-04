def stamp_to_ns(sec, nanosec):
    """把时间戳（sec + nanosec）转化为nanosec"""
    if not isinstance(sec, int) or not isinstance(nanosec, int):
        raise ValueError("stamp fields must be integers")
    if not 0 <= nanosec < 1_000_000_000:
        raise ValueError("nanosec out of range")
    return sec * 1_000_000_000 + nanosec

def main():
    print(stamp_to_ns(2,300000000))

if __name__ == "__main__":
    main()