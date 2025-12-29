def searchInsert(nums,target):
        n=len(nums)
        low=0
        high=n-1
        idx=len(nums)
        while low<=high:
            mid=(low+high)//2
            if nums[mid]>=target:
                idx=mid
                high=mid-1
            else:
                low=mid+1
        return idx            
nums=[1,4,3,5,7,8]
target=2
print(searchInsert(nums,target))

        