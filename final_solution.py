def find_missing_ranges(frames: list[int]) -> dict:
    # Edge case: empty input
    if not frames:
        return {"gaps": [], "longest_gap": None, "missing_count": 0}
    
    # Find min and max frame numbers without using sort
    min_frame = frames[0]
    max_frame = frames[0]
    
    for frame in frames:
        if frame < min_frame:
            min_frame = frame
        if frame > max_frame:
            max_frame = frame
    
    # Create boolean array to mark received frames
    # Index represents frame number, value represents if received
    received = [False] * (max_frame + 1)
    
    # Mark all received frames as True
    for frame in frames:
        received[frame] = True
    
    # Find gaps by scanning the range from min to max
    gaps = []
    i = min_frame
    
    while i <= max_frame:
        if not received[i]:
            # Found start of a gap
            gap_start = i
            
            # Find end of this gap
            while i <= max_frame and not received[i]:
                i += 1
            
            gap_end = i - 1
            gaps.append([gap_start, gap_end])
        else:
            i += 1
    
    # Calculate missing count and find longest gap
    missing_count = 0
    longest_gap = None
    max_gap_length = 0
    
    for gap in gaps:
        gap_length = gap[1] - gap[0] + 1
        missing_count += gap_length
        
        if gap_length > max_gap_length:
            max_gap_length = gap_length
            longest_gap = gap
    
    return {
        "gaps": gaps,
        "longest_gap": longest_gap,
        "missing_count": missing_count
    }


# Test with the provided example
frames = [1, 2, 3, 5, 6, 10, 11, 16]
result = find_missing_ranges(frames)
print(result)
