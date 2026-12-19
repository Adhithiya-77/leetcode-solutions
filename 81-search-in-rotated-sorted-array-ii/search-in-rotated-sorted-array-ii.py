class Solution(object):
    def search(self, nums, target):
        left =0
        right = len(nums) -1

        while left <= right:
            mid = (left+right)//2

            if nums[mid]  == target:
                return True
            if nums[mid] == nums[left]  and nums[mid] == nums[right]:
                left+=1
                right-=1
                continue

            if nums[mid] <= nums[right]:
                if nums[mid] <= target and nums[right] >= target:
                    left = mid+1

                else:
                    right = mid -1
            else:
                if nums[left] <= target and nums[mid] >= target:
                    right = mid-1
                else:
                    left = mid+1  

        return False                                    