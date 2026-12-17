def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    ans = 0
    for path in paths:
        a = 1
        for m in path:
            a *= m
        ans += a
    return ans


